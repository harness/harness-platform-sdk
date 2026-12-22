"""Unit tests for ApiKeysApi."""

from unittest.mock import MagicMock

import pytest

from harness_platform_sdk.client import HarnessClient, HarnessConfigException
from harness_platform_sdk.exceptions import ApiError
from harness_platform_sdk.models.ng_api.api_keys import ApiKeyCreateRequest, ApiKeyResponse
from harness_platform_sdk.ng_api.api_keys import ApiKeysApi
from harness_platform_sdk.scope import Scope


class TestApiKeysApi:
    """Test suite for ApiKeysApi."""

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
            return "/ng/api/apikey"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create ApiKeysApi instance."""
        return ApiKeysApi(mock_client)

    @pytest.fixture
    def sample_response(self):
        """Sample API key response (as returned by the aggregate endpoint)."""
        return {
            "apiKey": {
                "identifier": "my_key",
                "name": "My Key",
                "accountIdentifier": "acc123",
                "orgIdentifier": "org123",
                "projectIdentifier": "proj123",
                "parentIdentifier": "svc_account",
                "apiKeyType": "SERVICE_ACCOUNT",
                "defaultTimeToExpireToken": 2592000000,
                "tags": {"env": "test"},
            },
            "tokensCount": 2,
        }

    # ------------------------------------------------------------------
    # Static configuration
    # ------------------------------------------------------------------

    def test_static_properties(self, api):
        """Static configuration properties have the expected values."""
        assert api.root_api_path == "/ng/api/apikey"
        assert api.unwrap_key == "apiKey"
        assert api.wrap_key == ""
        assert api.should_wrap is False

    def test_valid_types(self, api):
        """All supported key types map to their API enum values."""
        assert api.valid_types == {
            "user": "USER",
            "service_account": "SERVICE_ACCOUNT",
            "ssh_key": "SSH_KEY",
            "pgp_key": "PGP_KEY",
            "scoped_token": "SCOPED_TOKEN",
        }

    def test_default_params_unset_before_scope_resolved(self, api):
        """Default params and resolved scope are None until a scope is set."""
        assert api.default_params is None
        assert api.resolved_scope is None

    def test_resolved_scope_setter_configures_default_params(self, api, mock_client, scope):
        """Setting the scope resolves it and derives default params."""
        api.resolved_scope = scope

        assert api.resolved_scope == scope
        assert api.default_params["accountIdentifier"] == "acc123"
        mock_client._resolve_scope.assert_called_once_with(scope)

    def test_default_params_omit_org_and_project_for_account_scope(self, api, mock_client):
        """Org and project templates are only requested when present on the scope."""
        api.default_params = Scope(account_id="acc123")

        template = mock_client._build_url.call_args.args[0]
        assert template == "accountIdentifier={account_id}"

    # ------------------------------------------------------------------
    # _query_payload
    # ------------------------------------------------------------------

    def test_query_payload(self, api, scope):
        """Query payload carries the parent identifier and mapped key type."""
        api.resolved_scope = scope

        payload = api._query_payload(
            parent_identifier="svc_account", api_key_type="service_account"
        )

        assert payload["parentIdentifier"] == ["svc_account"]
        assert payload["apiKeyType"] == ["SERVICE_ACCOUNT"]
        assert payload["accountIdentifier"] == "acc123"

    def test_query_payload_key_type_is_case_insensitive(self, api, scope):
        """Key type lookup ignores case."""
        api.resolved_scope = scope

        payload = api._query_payload(parent_identifier="svc", api_key_type="USER")

        assert payload["apiKeyType"] == ["USER"]

    def test_query_payload_invalid_key_type(self, api, scope):
        """An unknown key type raises a config exception listing valid values."""
        api.resolved_scope = scope

        with pytest.raises(HarnessConfigException, match="Invalid 'api_key_type' bogus"):
            api._query_payload(parent_identifier="svc", api_key_type="bogus")

    # ------------------------------------------------------------------
    # _wrapped_body
    # ------------------------------------------------------------------

    def test_wrapped_body_injects_scope_and_maps_fields(self, api, scope):
        """Scope identifiers are injected and snake_case keys become camelCase."""
        api.resolved_scope = scope
        body = ApiKeyCreateRequest(
            identifier="my_key",
            name="My Key",
            parent_identifier="svc_account",
            api_key_type="service_account",
        )

        result = api._wrapped_body(body)

        assert result["accountIdentifier"] == "acc123"
        assert result["orgIdentifier"] == "org123"
        assert result["projectIdentifier"] == "proj123"
        assert result["parentIdentifier"] == "svc_account"
        assert result["apiKeyType"] == "SERVICE_ACCOUNT"
        assert "parent_identifier" not in result
        assert "api_key_type" not in result

    def test_wrapped_body_invalid_key_type(self, api, scope):
        """An unknown key type in the body raises a config exception."""
        api.resolved_scope = scope
        body = ApiKeyCreateRequest(
            identifier="my_key",
            name="My Key",
            parent_identifier="svc_account",
            api_key_type="bogus",
        )

        with pytest.raises(HarnessConfigException):
            api._wrapped_body(body)

    # ------------------------------------------------------------------
    # _unwrapped_response
    # ------------------------------------------------------------------

    def test_unwrapped_response_flattens_nested_key(self, api, sample_response):
        """The nested apiKey object is flattened into the response model."""
        result = api._unwrapped_response(sample_response)

        assert isinstance(result, ApiKeyResponse)
        assert result.identifier == "my_key"
        assert result.api_key_type == "SERVICE_ACCOUNT"
        assert result.tokens_count == 2

    def test_unwrapped_response_with_data_envelope(self, api, sample_response):
        """A response wrapped in a data envelope is unwrapped first."""
        result = api._unwrapped_response({"data": sample_response})

        assert result.identifier == "my_key"

    # ------------------------------------------------------------------
    # CRUD operations
    # ------------------------------------------------------------------

    def test_get_success(self, api, mock_client, scope, sample_response):
        """Get returns the unwrapped key and queries by parent and type."""
        mock_client._get = MagicMock(return_value=sample_response)

        result = api.get("svc_account", "service_account", "my_key", scope=scope)

        assert result.identifier == "my_key"
        params = mock_client._get.call_args.kwargs["params"]
        assert params["parentIdentifier"] == ["svc_account"]
        assert params["apiKeyType"] == ["SERVICE_ACCOUNT"]

    def test_get_empty_response_returns_empty_dict(self, api, mock_client, scope):
        """An empty response from the API results in an empty dict."""
        mock_client._get = MagicMock(return_value={})

        assert api.get("svc_account", "service_account", "missing", scope=scope) == {}

    def test_get_not_found(self, api, mock_client, scope):
        """API errors from get are propagated."""
        mock_client._get = MagicMock(side_effect=ApiError(404, "Not found", {}))

        with pytest.raises(ApiError):
            api.get("svc_account", "service_account", "missing", scope=scope)

    def test_list_paginates_with_query_payload(self, api, mock_client, scope):
        """List delegates to _paginate with the parent and key type filters."""
        mock_client._paginate = MagicMock(return_value=iter([]))

        api.list("svc_account", "service_account", scope=scope, searchTerm="abc")

        kwargs = mock_client._paginate.call_args.kwargs
        assert kwargs["response_model"] is ApiKeyResponse
        assert kwargs["unwrap_field"] == "apiKey"
        assert kwargs["params"]["searchTerm"] == "abc"
        assert kwargs["params"]["parentIdentifier"] == ["svc_account"]
        assert kwargs["params"]["apiKeyType"] == ["SERVICE_ACCOUNT"]

    def test_list_invalid_key_type(self, api, scope):
        """List rejects an unknown key type before making any request."""
        with pytest.raises(HarnessConfigException):
            api.list("svc_account", "bogus", scope=scope)

    def test_create_success(self, api, mock_client, scope, sample_response):
        """Create posts the wrapped body and returns the response model."""
        mock_client._post = MagicMock(return_value=sample_response)
        body = ApiKeyCreateRequest(
            identifier="my_key",
            name="My Key",
            parent_identifier="svc_account",
            api_key_type="service_account",
        )

        result = api.create(body, scope=scope)

        assert result.identifier == "my_key"
        sent = mock_client._post.call_args.kwargs["body"]
        assert sent["identifier"] == "my_key"
        assert sent["accountIdentifier"] == "acc123"

    def test_create_validation_error(self, api, mock_client, scope):
        """API errors from create are propagated."""
        mock_client._post = MagicMock(side_effect=ApiError(400, "Bad request", {}))

        with pytest.raises(HarnessConfigException):
            api.create(
                ApiKeyCreateRequest(identifier="", name="", parent_identifier="", api_key_type=""),
                scope=scope,
            )

    def test_update_success(self, api, mock_client, scope, sample_response):
        """Update puts the wrapped body and returns the response model."""
        sample_response["apiKey"]["name"] = "Renamed"
        mock_client._put = MagicMock(return_value=sample_response)
        body = ApiKeyCreateRequest(
            identifier="my_key",
            name="Renamed",
            parent_identifier="svc_account",
            api_key_type="service_account",
        )

        result = api.update("my_key", body, scope=scope)

        assert result.name == "Renamed"
        mock_client._put.assert_called_once()

    def test_delete_success(self, api, mock_client, scope):
        """Delete passes the parent and key type filters."""
        mock_client._delete = MagicMock(return_value={"status": "SUCCESS"})

        result = api.delete("svc_account", "service_account", "my_key", scope=scope)

        assert result == {"status": "SUCCESS"}
        params = mock_client._delete.call_args.kwargs["params"]
        assert params["parentIdentifier"] == ["svc_account"]
        assert params["apiKeyType"] == ["SERVICE_ACCOUNT"]

    def test_delete_forbidden(self, api, mock_client, scope):
        """API errors from delete are propagated."""
        mock_client._delete = MagicMock(side_effect=ApiError(403, "Forbidden", {}))

        with pytest.raises(ApiError):
            api.delete("svc_account", "service_account", "my_key", scope=scope)
