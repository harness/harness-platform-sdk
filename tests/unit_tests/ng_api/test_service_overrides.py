"""Unit tests for ServiceOverridesApi."""

from unittest.mock import MagicMock

import pytest

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.config import HarnessConfig
from harness_platform_sdk.exceptions import ApiError
from harness_platform_sdk.models.ng_api.service_overrides import (
    ServiceOverrideCreateRequest,
    ServiceOverrideResponse,
)
from harness_platform_sdk.ng_api.service_overrides import ServiceOverridesApi
from harness_platform_sdk.scope import Scope


class TestServiceOverridesApi:
    """Test suite for ServiceOverridesApi."""

    @pytest.fixture
    def scope(self):
        """Project-level scope."""
        return Scope(account_id="acc123", org="org123", project="proj123")

    @pytest.fixture
    def mock_client(self, scope):
        """Create mock HarnessClient."""
        client = MagicMock(spec=HarnessClient)
        client._config = MagicMock(spec=HarnessConfig)
        client._config.merge_duplicates = HarnessConfig.merge_duplicates.__get__(client._config)
        client._resolve_scope = MagicMock(return_value=scope)

        def build_url_side_effect(*args, **kwargs):
            if kwargs.get("is_params"):
                return {
                    "accountIdentifier": "acc123",
                    "orgIdentifier": "org123",
                    "projectIdentifier": "proj123",
                }
            return "/ng/api/serviceOverrides"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create ServiceOverridesApi instance."""
        return ServiceOverridesApi(mock_client)

    @pytest.fixture
    def sample_override(self):
        """Sample service override payload with embedded YAML."""
        return {
            "identifier": "env1_svc1",
            "accountId": "acc123",
            "orgIdentifier": "org123",
            "projectIdentifier": "proj123",
            "environmentRef": "env1",
            "serviceRef": "svc1",
            "type": "ENV_SERVICE_OVERRIDE",
            "spec": {"variables": []},
            "yaml": (
                "overrides:\n"
                "  variables:\n"
                "    - name: region\n"
                "      type: String\n"
                "      value: us-east-1\n"
                "  manifests: []\n"
            ),
        }

    # ------------------------------------------------------------------
    # Static configuration
    # ------------------------------------------------------------------

    def test_static_properties(self, api):
        """Static configuration properties have the expected values."""
        assert api.root_api_path == "/ng/api/serviceOverrides"
        assert api.wrap_key is None
        assert api.unwrap_key is None
        assert api.should_wrap is False

    def test_default_params_unset_before_scope_resolved(self, api):
        """Default params and resolved scope are None until a scope is set."""
        assert api.default_params is None
        assert api.resolved_scope is None

    def test_resolved_scope_setter_configures_default_params(self, api, scope):
        """Setting the scope resolves it and derives default params."""
        api.resolved_scope = scope

        assert api.resolved_scope == scope
        assert api.default_params["orgIdentifier"] == "org123"

    def test_default_params_omit_org_and_project_for_account_scope(self, api, mock_client):
        """Org and project templates are skipped for an account scope."""
        api.default_params = Scope(account_id="acc123")

        assert mock_client._build_url.call_args.args[0] == "accountIdentifier={account_id}"

    # ------------------------------------------------------------------
    # _wrapped_body
    # ------------------------------------------------------------------

    def test_wrapped_body_nests_spec_and_uses_api_keys(self, api, scope):
        """Override sections move under spec using the API's camelCase names."""
        api.resolved_scope = scope
        body = ServiceOverrideCreateRequest(
            environment_identifier="env1",
            service_identifier="svc1",
            override_type="ENV_SERVICE_OVERRIDE",
            variables=[{"name": "region", "type": "String", "value": "us-east-1"}],
        )

        result = api._wrapped_body(body)

        assert result["environmentRef"] == "env1"
        assert result["serviceRef"] == "svc1"
        assert result["type"] == "ENV_SERVICE_OVERRIDE"
        assert result["orgIdentifier"] == "org123"
        assert result["projectIdentifier"] == "proj123"
        assert result["spec"]["variables"] == [
            {"name": "region", "type": "String", "value": "us-east-1"}
        ]

    def test_wrapped_body_merges_duplicate_list_entries(self, api, scope):
        """Duplicate list entries are merged by name before sending."""
        api.resolved_scope = scope
        body = ServiceOverrideCreateRequest(
            environment_identifier="env1",
            override_type="ENV_GLOBAL_OVERRIDE",
            variables=[
                {"name": "region", "type": "String"},
                {"name": "region", "value": "us-east-1"},
            ],
        )

        result = api._wrapped_body(body)

        assert result["spec"]["variables"] == [
            {"name": "region", "type": "String", "value": "us-east-1"}
        ]

    def test_wrapped_body_passes_dict_sections_through(self, api, scope):
        """Dict-typed sections are not merged and are nested as-is."""
        api.resolved_scope = scope
        body = ServiceOverrideCreateRequest(
            environment_identifier="env1",
            override_type="ENV_GLOBAL_OVERRIDE",
            application_settings={"spec": {"files": []}},
        )

        result = api._wrapped_body(body)

        assert result["spec"]["applicationSettings"] == {"spec": {"files": []}}

    # ------------------------------------------------------------------
    # _unwrapped_response
    # ------------------------------------------------------------------

    def test_unwrapped_response_extracts_yaml_overrides(self, api, sample_override):
        """Override sections are parsed out of the embedded YAML."""
        result = api._unwrapped_response(sample_override)

        assert isinstance(result, ServiceOverrideResponse)
        assert result.identifier == "env1_svc1"
        assert result.environment_identifier == "env1"
        assert result.service_identifier == "svc1"
        assert result.override_type == "ENV_SERVICE_OVERRIDE"
        assert result.model_extra == {}

    def test_unwrapped_response_with_data_envelope(self, api, sample_override):
        """A response wrapped in a data envelope is unwrapped first."""
        result = api._unwrapped_response({"data": sample_override})

        assert result.identifier == "env1_svc1"

    def test_unwrapped_response_without_yaml(self, api):
        """A payload without YAML or spec is converted directly."""
        result = api._unwrapped_response({"identifier": "env1", "environmentRef": "env1"})

        assert result.identifier == "env1"

    # ------------------------------------------------------------------
    # CRUD operations
    # ------------------------------------------------------------------

    def test_list_posts_type_filter_and_unwraps_items(
        self, api, mock_client, scope, sample_override
    ):
        """List posts the override type and converts each returned item."""
        mock_client._paginate = MagicMock(return_value=[sample_override])

        results = list(api.list("ENV_SERVICE_OVERRIDE", scope=scope, searchTerm="svc"))

        assert len(results) == 1
        assert results[0].identifier == "env1_svc1"
        kwargs = mock_client._paginate.call_args.kwargs
        assert kwargs["method"] == "post"
        assert kwargs["params"]["type"] == "ENV_SERVICE_OVERRIDE"
        assert kwargs["params"]["searchTerm"] == "svc"
        assert kwargs["params"]["accountIdentifier"] == "acc123"

    def test_list_empty(self, api, mock_client, scope):
        """List with no results yields nothing."""
        mock_client._paginate = MagicMock(return_value=[])

        assert list(api.list("ENV_GLOBAL_OVERRIDE", scope=scope)) == []

    @pytest.mark.parametrize(
        ("service", "infra", "expected"),
        [
            (None, None, "env1"),
            ("svc1", None, "env1_svc1"),
            ("svc1", "infra1", "env1_svc1_infra1"),
            (None, "infra1", "env1_infra1"),
        ],
    )
    def test_get_builds_identifier(
        self, api, mock_client, scope, sample_override, service, infra, expected
    ):
        """The override identifier is composed from environment, service and infra."""
        mock_client._get = MagicMock(return_value=sample_override)

        api.get("env1", service_identifier=service, infra_identifier=infra, scope=scope)

        build_kwargs = mock_client._build_url.call_args_list[-1].kwargs
        assert build_kwargs["identifier"] == expected

    def test_get_explicit_identifier_overrides_composition(
        self, api, mock_client, scope, sample_override
    ):
        """An explicit identifier kwarg wins over the composed identifier."""
        mock_client._get = MagicMock(return_value=sample_override)

        api.get("env1", service_identifier="svc1", scope=scope, identifier="custom_id")

        assert mock_client._build_url.call_args_list[-1].kwargs["identifier"] == "custom_id"

    def test_get_success(self, api, mock_client, scope, sample_override):
        """Get returns the converted override."""
        mock_client._get = MagicMock(return_value=sample_override)

        result = api.get("env1", service_identifier="svc1", scope=scope)

        assert result.identifier == "env1_svc1"

    def test_get_empty_response_returns_empty_dict(self, api, mock_client, scope):
        """An empty response from the API results in an empty dict."""
        mock_client._get = MagicMock(return_value=None)

        assert api.get("env1", scope=scope) == {}

    def test_get_not_found(self, api, mock_client, scope):
        """API errors from get are propagated."""
        mock_client._get = MagicMock(side_effect=ApiError(404, "Not found", {}))

        with pytest.raises(ApiError):
            api.get("missing", scope=scope)

    def test_create_success(self, api, mock_client, scope, sample_override):
        """Create posts the nested body and returns the response model."""
        mock_client._post = MagicMock(return_value={"data": sample_override})
        mock_client._unwrap_response = MagicMock(return_value=sample_override)
        body = ServiceOverrideCreateRequest(
            environment_identifier="env1",
            service_identifier="svc1",
            override_type="ENV_SERVICE_OVERRIDE",
        )

        result = api.create(body, scope=scope)

        assert result.identifier == "env1_svc1"
        sent = mock_client._post.call_args.kwargs["body"]
        assert sent["environmentRef"] == "env1"
        assert "spec" in sent

    def test_create_validation_error(self, api, mock_client, scope):
        """API errors from create are propagated."""
        mock_client._post = MagicMock(side_effect=ApiError(400, "Bad request", {}))
        body = ServiceOverrideCreateRequest(environment_identifier="env1")

        with pytest.raises(ApiError):
            api.create(body, scope=scope)

    def test_update_success(self, api, mock_client, scope, sample_override):
        """Update puts the nested body and returns the response model."""
        mock_client._put = MagicMock(return_value={"data": sample_override})
        mock_client._unwrap_response = MagicMock(return_value=sample_override)
        body = ServiceOverrideCreateRequest(
            environment_identifier="env1",
            service_identifier="svc1",
            override_type="ENV_SERVICE_OVERRIDE",
        )

        result = api.update("env1_svc1", body, scope=scope)

        assert result.identifier == "env1_svc1"
        mock_client._put.assert_called_once()

    def test_delete_success(self, api, mock_client, scope):
        """Delete returns the API response."""
        mock_client._delete = MagicMock(return_value={"status": "SUCCESS"})

        assert api.delete("env1_svc1", scope=scope) == {"status": "SUCCESS"}

    def test_delete_merges_extra_params(self, api, mock_client, scope):
        """Extra keyword arguments are added to the delete query parameters."""
        mock_client._delete = MagicMock(return_value={})

        api.delete("env1_svc1", scope=scope, forceDelete="true")

        params = mock_client._delete.call_args.kwargs["params"]
        assert params["forceDelete"] == "true"
        assert params["accountIdentifier"] == "acc123"

    def test_delete_forbidden(self, api, mock_client, scope):
        """API errors from delete are propagated."""
        mock_client._delete = MagicMock(side_effect=ApiError(403, "Forbidden", {}))

        with pytest.raises(ApiError):
            api.delete("env1_svc1", scope=scope)
