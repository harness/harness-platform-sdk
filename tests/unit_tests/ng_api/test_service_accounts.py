"""Unit tests for ServiceAccountsApi."""

from unittest.mock import MagicMock

import pytest

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.exceptions import ApiError
from harness_platform_sdk.models.ng_api.service_accounts import (
    ServiceAccountCreateRequest,
    ServiceAccountListResponse,
    ServiceAccountResponse,
)
from harness_platform_sdk.ng_api.service_accounts import ServiceAccountsApi
from harness_platform_sdk.scope import Scope


class TestServiceAccountsApi:
    """Test suite for ServiceAccountsApi."""

    @pytest.fixture
    def scope(self):
        """Project-level scope."""
        return Scope(account_id="acc123", org="org123", project="proj123")

    @pytest.fixture
    def mock_client(self, scope):
        """Create mock HarnessClient."""
        client = MagicMock(spec=HarnessClient)
        client._resolve_scope = MagicMock(return_value=scope)

        def build_url_side_effect(*args, **kwargs):
            if kwargs.get("is_params"):
                return {
                    "accountIdentifier": "acc123",
                    "orgIdentifier": "org123",
                    "projectIdentifier": "proj123",
                }
            return "/ng/api/serviceaccount"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create ServiceAccountsApi instance."""
        return ServiceAccountsApi(mock_client)

    @pytest.fixture
    def sample_account(self):
        """Sample service account payload."""
        return {
            "identifier": "sdk_sa",
            "name": "SDK SA",
            "accountIdentifier": "acc123",
            "orgIdentifier": "org123",
            "projectIdentifier": "proj123",
            "description": "SDK service account",
            "tags": {"team": "platform"},
            "createdAt": 1234567890000,
            "lastModifiedAt": 1234567890000,
        }

    def test_static_properties(self, api):
        """Static configuration properties have the expected values."""
        assert api.root_api_path == "/ng/api/serviceaccount"
        assert api.unwrap_key == "serviceAccount"
        assert api.wrap_key == ""
        assert api.should_wrap is False

    def test_default_params_unset_before_scope_resolved(self, api):
        """Default params and resolved scope are None until a scope is set."""
        assert api.default_params is None
        assert api.resolved_scope is None

    def test_resolved_scope_setter_configures_default_params(self, api, mock_client, scope):
        """Setting the scope resolves it and derives default params."""
        api.resolved_scope = scope

        assert api.resolved_scope == scope
        assert api.default_params["projectIdentifier"] == "proj123"

    def test_default_params_include_org_and_project_templates(self, api, mock_client, scope):
        """Org and project templates are requested for a project scope."""
        api.default_params = scope

        template = mock_client._build_url.call_args.args[0]
        assert template == (
            "accountIdentifier={account_id}&orgIdentifier={org}&projectIdentifier={project}"
        )

    def test_default_params_omit_org_and_project_for_account_scope(self, api, mock_client):
        """Org and project templates are skipped for an account scope."""
        api.default_params = Scope(account_id="acc123")

        template = mock_client._build_url.call_args.args[0]
        assert template == "accountIdentifier={account_id}"

    def test_wrapped_body_injects_scope(self, api, scope):
        """Missing scope identifiers are filled from the resolved scope."""
        api.resolved_scope = scope
        body = ServiceAccountCreateRequest(
            identifier="sdk_sa", name="SDK SA", email="sdk_sa@example.com"
        )

        result = api._wrapped_body(body)

        assert result["accountIdentifier"] == "acc123"
        assert result["orgIdentifier"] == "org123"
        assert result["projectIdentifier"] == "proj123"
        assert result["email"] == "sdk_sa@example.com"

    def test_wrapped_body_yaml_when_wrapping_enabled(self, api, scope, monkeypatch):
        """With wrapping enabled, the body can be rendered as YAML."""
        monkeypatch.setattr(ServiceAccountsApi, "should_wrap", property(lambda self: True))
        monkeypatch.setattr(ServiceAccountsApi, "wrap_key", property(lambda self: "serviceAccount"))
        api.resolved_scope = scope
        body = ServiceAccountCreateRequest(identifier="sdk_sa", name="SDK SA", email="a@b.com")

        wrapped = api._wrapped_body(body)
        rendered = api._wrapped_body(body, is_yaml=True)

        assert wrapped["serviceAccount"]["identifier"] == "sdk_sa"
        assert isinstance(rendered, str)
        assert "serviceAccount:" in rendered

    def test_unwrapped_response_plain(self, api, sample_account):
        """A flat payload is converted directly."""
        result = api._unwrapped_response(sample_account)

        assert isinstance(result, ServiceAccountResponse)
        assert result.identifier == "sdk_sa"

    def test_unwrapped_response_data_and_nested_key(self, api, sample_account):
        """Data envelope and nested serviceAccount key are both unwrapped."""
        result = api._unwrapped_response({"data": {"serviceAccount": sample_account}})

        assert result.identifier == "sdk_sa"
        assert result.name == "SDK SA"

    def test_unwrapped_response_carries_aggregate_metadata(self, api, sample_account):
        """Aggregate-level counters are copied onto the response model."""
        raw = {
            "serviceAccount": sample_account,
            "tokensCount": 3,
            "roleAssignmentsMetadataDTO": [{"roleIdentifier": "admin"}],
        }

        result = api._unwrapped_response(raw)

        assert result.model_extra["tokensCount"] == 3
        assert result.model_extra["roleAssignmentsMetadataDTO"] == [{"roleIdentifier": "admin"}]

    def test_get_success(self, api, mock_client, scope, sample_account):
        """Get hits the aggregate endpoint and returns the model."""
        mock_client._get = MagicMock(return_value={"serviceAccount": sample_account})

        result = api.get("sdk_sa", scope=scope)

        assert result.identifier == "sdk_sa"
        url_template = mock_client._build_url.call_args_list[-1].args[0]
        assert url_template == "{root_api_path}/aggregate/{identifier}"

    def test_get_empty_response_returns_empty_dict(self, api, mock_client, scope):
        """An empty response from the API results in an empty dict."""
        mock_client._get = MagicMock(return_value={})

        assert api.get("missing", scope=scope) == {}

    def test_get_not_found(self, api, mock_client, scope):
        """API errors from get are propagated."""
        mock_client._get = MagicMock(side_effect=ApiError(404, "Not found", {}))

        with pytest.raises(ApiError):
            api.get("missing", scope=scope)

    def test_list_paginates(self, api, mock_client, scope):
        """List delegates to _paginate with the list response model."""
        mock_client._paginate = MagicMock(return_value=iter([]))

        api.list(scope=scope, searchTerm="sdk")

        kwargs = mock_client._paginate.call_args.kwargs
        assert kwargs["response_model"] is ServiceAccountListResponse
        assert kwargs["unwrap_field"] == "serviceAccount"
        assert kwargs["params"]["searchTerm"] == "sdk"
        assert kwargs["params"]["accountIdentifier"] == "acc123"

    def test_create_success(self, api, mock_client, scope, sample_account):
        """Create posts the wrapped body and returns the model."""
        mock_client._post = MagicMock(return_value={"serviceAccount": sample_account})
        body = ServiceAccountCreateRequest(identifier="sdk_sa", name="SDK SA", email="a@b.com")

        result = api.create(body, scope=scope)

        assert result.identifier == "sdk_sa"
        sent = mock_client._post.call_args.kwargs["body"]
        assert sent["accountIdentifier"] == "acc123"

    def test_create_validation_error(self, api, mock_client, scope):
        """API errors from create are propagated."""
        mock_client._post = MagicMock(side_effect=ApiError(400, "Bad request", {}))
        body = ServiceAccountCreateRequest(identifier="", name="", email="")

        with pytest.raises(ApiError):
            api.create(body, scope=scope)

    def test_update_success(self, api, mock_client, scope, sample_account):
        """Update puts the wrapped body and returns the model."""
        sample_account["name"] = "Renamed"
        mock_client._put = MagicMock(return_value={"serviceAccount": sample_account})
        body = ServiceAccountCreateRequest(identifier="sdk_sa", name="Renamed", email="a@b.com")

        result = api.update("sdk_sa", body, scope=scope)

        assert result.name == "Renamed"
        url_template = mock_client._build_url.call_args_list[-1].args[0]
        assert url_template == "{root_api_path}/{identifier}"

    def test_delete_success(self, api, mock_client, scope):
        """Delete returns the API response."""
        mock_client._delete = MagicMock(return_value={"status": "SUCCESS"})

        assert api.delete("sdk_sa", scope=scope) == {"status": "SUCCESS"}

    def test_delete_forbidden(self, api, mock_client, scope):
        """API errors from delete are propagated."""
        mock_client._delete = MagicMock(side_effect=ApiError(403, "Forbidden", {}))

        with pytest.raises(ApiError):
            api.delete("sdk_sa", scope=scope)
