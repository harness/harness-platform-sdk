"""Unit tests for ApiTokensApi."""

from unittest.mock import MagicMock

import pytest

from harness_platform_sdk.client import HarnessClient, HarnessConfigException, HarnessSdkError
from harness_platform_sdk.exceptions import ApiError
from harness_platform_sdk.models.ng_api.api_tokens import (
    ApiTokenCreateServiceAccountRequest,
    ApiTokenResponse,
)
from harness_platform_sdk.ng_api import api_tokens as api_tokens_module
from harness_platform_sdk.ng_api.api_tokens import ApiTokensApi
from harness_platform_sdk.scope import Scope


class TestApiTokensApi:
    """Test suite for ApiTokensApi."""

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
            return "/ng/api/token"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create ApiTokensApi instance."""
        return ApiTokensApi(mock_client)

    @pytest.fixture
    def sample_token(self):
        """Sample token payload (matches the recorded response shape)."""
        return {
            "identifier": "sdk_token",
            "name": "SDK Token",
            "accountIdentifier": "acc123",
            "apiKeyIdentifier": "sdk_key",
            "apiKeyType": "SERVICE_ACCOUNT",
            "parentIdentifier": "sdk_sa",
            "orgIdentifier": "org123",
            "projectIdentifier": "proj123",
            "valid": True,
            "validFrom": 1797876890754,
            "validTo": 4102380000000,
            "tags": {},
        }

    @pytest.fixture
    def create_body(self):
        """Service account token creation request."""
        return ApiTokenCreateServiceAccountRequest(
            identifier="sdk_token",
            name="SDK Token",
            parentIdentifier="sdk_sa",
            apiKeyIdentifier="sdk_key",
            apiKeyType="service_account",
            validFrom=1797876890754,
            validTo=4102380000000,
        )

    @pytest.fixture
    def no_sleep(self, monkeypatch):
        """Prevent the create() retry loop from sleeping."""
        sleep = MagicMock()
        monkeypatch.setattr(api_tokens_module.time, "sleep", sleep)
        return sleep

    # ------------------------------------------------------------------
    # Static configuration
    # ------------------------------------------------------------------

    def test_static_properties(self, api):
        """Static configuration properties have the expected values."""
        assert api.root_api_path == "/ng/api/token"
        assert api.unwrap_key == "token"
        assert api.wrap_key == ""
        assert api.should_wrap is False

    def test_valid_types(self, api):
        """All supported key types map to their API enum values."""
        assert api.valid_types["service_account"] == "SERVICE_ACCOUNT"
        assert set(api.valid_types) == {
            "user",
            "service_account",
            "ssh_key",
            "pgp_key",
            "scoped_token",
        }

    def test_default_params_unset_before_scope_resolved(self, api):
        """Default params and resolved scope are None until a scope is set."""
        assert api.default_params is None
        assert api.resolved_scope is None

    def test_resolved_scope_setter_configures_default_params(self, api, scope):
        """Setting the scope resolves it and derives default params."""
        api.resolved_scope = scope

        assert api.resolved_scope == scope
        assert api.default_params["accountIdentifier"] == "acc123"

    def test_default_params_omit_org_and_project_for_account_scope(self, api, mock_client):
        """Org and project templates are skipped for an account scope."""
        api.default_params = Scope(account_id="acc123")

        assert mock_client._build_url.call_args.args[0] == "accountIdentifier={account_id}"

    # ------------------------------------------------------------------
    # _query_payload
    # ------------------------------------------------------------------

    def test_query_payload(self, api, scope):
        """Query payload carries parent, key identifier and mapped key type."""
        api.resolved_scope = scope

        payload = api._query_payload("sdk_sa", "sdk_key", "service_account")

        assert payload["parentIdentifier"] == ["sdk_sa"]
        assert payload["apiKeyIdentifier"] == ["sdk_key"]
        assert payload["apiKeyType"] == ["SERVICE_ACCOUNT"]

    def test_query_payload_invalid_key_type(self, api, scope):
        """An unknown key type raises a config exception."""
        api.resolved_scope = scope

        with pytest.raises(HarnessConfigException, match="Invalid 'api_key_type' bogus"):
            api._query_payload("sdk_sa", "sdk_key", "bogus")

    # ------------------------------------------------------------------
    # _wrapped_body
    # ------------------------------------------------------------------

    def test_wrapped_body_uses_camel_case_keys(self, api, scope, create_body):
        """The body is serialised with the API's camelCase names."""
        api.resolved_scope = scope

        result = api._wrapped_body(create_body)

        assert result["parentIdentifier"] == "sdk_sa"
        assert result["apiKeyIdentifier"] == "sdk_key"
        assert result["validFrom"] == 1797876890754
        assert result["validTo"] == 4102380000000
        assert not any("_" in key for key in result)

    def test_wrapped_body_injects_scope(self, api, scope, create_body):
        """Missing scope identifiers are filled from the resolved scope."""
        api.resolved_scope = scope

        result = api._wrapped_body(create_body)

        assert result["accountIdentifier"] == "acc123"
        assert result["orgIdentifier"] == "org123"
        assert result["projectIdentifier"] == "proj123"

    def test_wrapped_body_keeps_explicit_scope(self, api, scope):
        """Scope identifiers set on the body are not overwritten."""
        api.resolved_scope = scope
        body = ApiTokenCreateServiceAccountRequest(
            identifier="t",
            name="t",
            accountIdentifier="other_acc",
            orgIdentifier="other_org",
            projectIdentifier="other_proj",
            api_key_type="service_account",
            validFrom=1,
            validTo=2,
        )

        result = api._wrapped_body(body)

        assert result["accountIdentifier"] == "other_acc"
        assert result["orgIdentifier"] == "other_org"
        assert result["projectIdentifier"] == "other_proj"

    def test_wrapped_body_skips_missing_org_and_project(self, api, mock_client, create_body):
        """Org and project are omitted entirely for an account-level scope."""
        mock_client._resolve_scope = MagicMock(return_value=Scope(account_id="acc123"))
        api.resolved_scope = None

        result = api._wrapped_body(create_body)

        assert result["accountIdentifier"] == "acc123"
        assert "orgIdentifier" not in result
        assert "projectIdentifier" not in result

    def test_wrapped_body_maps_key_type(self, api, scope, create_body):
        """The key type is converted to its API enum value."""
        api.resolved_scope = scope

        assert api._wrapped_body(create_body)["apiKeyType"] == "SERVICE_ACCOUNT"

    def test_wrapped_body_invalid_key_type(self, api, scope):
        """An unknown key type in the body raises a config exception."""
        api.resolved_scope = scope
        body = ApiTokenCreateServiceAccountRequest(
            identifier="t", name="t", apiKeyType="bogus", validFrom=1, validTo=2
        )

        with pytest.raises(HarnessConfigException):
            api._wrapped_body(body)

    def test_wrapped_body_yaml_when_wrapping_enabled(self, api, scope, create_body, monkeypatch):
        """With wrapping enabled, the body can be wrapped or rendered as YAML."""
        monkeypatch.setattr(ApiTokensApi, "should_wrap", property(lambda self: True))
        monkeypatch.setattr(ApiTokensApi, "wrap_key", property(lambda self: "token"))
        api.resolved_scope = scope

        wrapped = api._wrapped_body(create_body)
        rendered = api._wrapped_body(create_body, is_yaml=True)

        assert wrapped["token"]["identifier"] == "sdk_token"
        assert isinstance(rendered, str)
        assert "token:" in rendered

    # ------------------------------------------------------------------
    # _unwrapped_response
    # ------------------------------------------------------------------

    def test_unwrapped_response_plain(self, api, sample_token):
        """A flat payload is converted directly."""
        result = api._unwrapped_response(sample_token)

        assert isinstance(result, ApiTokenResponse)
        assert result.identifier == "sdk_token"
        assert result.valid_from == 1797876890754

    def test_unwrapped_response_with_data_envelope(self, api, sample_token):
        """A response wrapped in a data envelope is unwrapped first."""
        result = api._unwrapped_response({"data": sample_token})

        assert result.identifier == "sdk_token"

    # ------------------------------------------------------------------
    # list / get
    # ------------------------------------------------------------------

    def test_list_paginates_with_query_payload(self, api, mock_client, scope):
        """List delegates to _paginate with parent, key and type filters."""
        mock_client._paginate = MagicMock(return_value=iter([]))

        api.list("sdk_sa", "sdk_key", "service_account", scope=scope, searchTerm="sdk")

        kwargs = mock_client._paginate.call_args.kwargs
        assert kwargs["response_model"] is ApiTokenResponse
        assert kwargs["unwrap_field"] == "token"
        assert kwargs["params"]["searchTerm"] == "sdk"
        assert kwargs["params"]["parentIdentifier"] == ["sdk_sa"]
        assert kwargs["params"]["apiKeyIdentifier"] == ["sdk_key"]
        assert kwargs["params"]["apiKeyType"] == ["SERVICE_ACCOUNT"]
        assert mock_client._build_url.call_args_list[-1].args[0] == "{root_api_path}/aggregate"

    def test_list_invalid_key_type(self, api, scope):
        """List rejects an unknown key type before making any request."""
        with pytest.raises(HarnessConfigException):
            api.list("sdk_sa", "sdk_key", "bogus", scope=scope)

    def test_get_returns_matching_token(self, api, mock_client, scope, sample_token):
        """Get scans the listing and returns the token with the right identifier."""
        other = {**sample_token, "identifier": "other_token"}
        mock_client._paginate = MagicMock(
            return_value=[ApiTokenResponse(**other), ApiTokenResponse(**sample_token)]
        )

        result = api.get("sdk_token", "sdk_sa", "sdk_key", "service_account", scope=scope)

        assert result.identifier == "sdk_token"

    def test_get_returns_empty_dict_when_missing(self, api, mock_client, scope, sample_token):
        """Get returns an empty dict when no token matches."""
        mock_client._paginate = MagicMock(return_value=[ApiTokenResponse(**sample_token)])

        assert api.get("nope", "sdk_sa", "sdk_key", "service_account", scope=scope) == {}

    # ------------------------------------------------------------------
    # create
    # ------------------------------------------------------------------

    def test_create_success_attaches_token_value(
        self, api, mock_client, scope, sample_token, create_body, no_sleep
    ):
        """Create looks the token up after posting and attaches the secret value."""
        mock_client._post = MagicMock(return_value={"status": "SUCCESS", "data": "pat.secret"})
        mock_client._paginate = MagicMock(return_value=[ApiTokenResponse(**sample_token)])

        result = api.create(create_body, scope=scope)

        assert result.identifier == "sdk_token"
        assert result.token == "pat.secret"
        sent = mock_client._post.call_args.kwargs["body"]
        assert sent["identifier"] == "sdk_token"
        no_sleep.assert_not_called()

    def test_create_retries_until_token_visible(
        self, api, mock_client, scope, sample_token, create_body, no_sleep
    ):
        """Create retries the lookup while the new token is not yet listed."""
        mock_client._post = MagicMock(return_value={"status": "SUCCESS", "data": "pat.secret"})
        mock_client._paginate = MagicMock(side_effect=[[], [], [ApiTokenResponse(**sample_token)]])

        result = api.create(create_body, scope=scope)

        assert result.token == "pat.secret"
        assert no_sleep.call_count == 2

    def test_create_raises_after_retries_exhausted(
        self, api, mock_client, scope, create_body, no_sleep
    ):
        """Create raises once the token never shows up in the listing."""
        mock_client._post = MagicMock(return_value={"status": "SUCCESS", "data": "pat.secret"})
        mock_client._paginate = MagicMock(side_effect=lambda *a, **k: [])

        with pytest.raises(HarnessSdkError, match="sdk_token"):
            api.create(create_body, scope=scope)

        assert no_sleep.call_count == 3

    def test_create_raises_on_non_success_status(self, api, mock_client, scope, create_body):
        """Create raises when the API does not report SUCCESS."""
        mock_client._post = MagicMock(return_value={"status": "ERROR"})

        with pytest.raises(HarnessSdkError):
            api.create(create_body, scope=scope)

    def test_create_api_error(self, api, mock_client, scope, create_body):
        """API errors from create are propagated."""
        mock_client._post = MagicMock(side_effect=ApiError(400, "Bad request", {}))

        with pytest.raises(ApiError):
            api.create(create_body, scope=scope)

    # ------------------------------------------------------------------
    # update / delete
    # ------------------------------------------------------------------

    def test_update_success(self, api, mock_client, scope, sample_token, create_body):
        """Update puts the camelCase body and returns the response model."""
        mock_client._put = MagicMock(return_value={"data": {**sample_token, "name": "Renamed"}})

        result = api.update("sdk_token", create_body, scope=scope)

        assert result.name == "Renamed"
        sent = mock_client._put.call_args.kwargs["body"]
        assert sent["parentIdentifier"] == "sdk_sa"
        assert mock_client._build_url.call_args_list[-1].args[0] == "{root_api_path}/{identifier}"

    def test_delete_success(self, api, mock_client, scope):
        """Delete passes the parent, key and type filters."""
        mock_client._delete = MagicMock(return_value={"status": "SUCCESS"})

        result = api.delete("sdk_token", "sdk_sa", "sdk_key", "service_account", scope=scope)

        assert result == {"status": "SUCCESS"}
        params = mock_client._delete.call_args.kwargs["params"]
        assert params["parentIdentifier"] == ["sdk_sa"]
        assert params["apiKeyIdentifier"] == ["sdk_key"]
        assert params["apiKeyType"] == ["SERVICE_ACCOUNT"]

    def test_delete_forbidden(self, api, mock_client, scope):
        """API errors from delete are propagated."""
        mock_client._delete = MagicMock(side_effect=ApiError(403, "Forbidden", {}))

        with pytest.raises(ApiError):
            api.delete("sdk_token", "sdk_sa", "sdk_key", "service_account", scope=scope)
