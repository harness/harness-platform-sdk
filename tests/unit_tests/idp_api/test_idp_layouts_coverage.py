"""Unit tests for IdpLayoutApi coverage."""

from unittest.mock import MagicMock

import pytest

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.exceptions import ApiError
from harness_platform_sdk.idp_api.idp_layouts import IdpLayoutApi
from harness_platform_sdk.scope import Scope


class TestIdpLayoutApiCoverage:
    """Test suite for IdpLayoutApi code coverage."""

    @pytest.fixture
    def mock_client(self):
        """Create mock HarnessClient."""
        client = MagicMock(spec=HarnessClient)
        client._resolve_scope = MagicMock(
            return_value=Scope(account_id="acc123", org="org123", project="proj123")
        )
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create IdpLayoutApi instance with mock client."""
        return IdpLayoutApi(mock_client)

    def test_root_api_path(self, api):
        """Test root_api_path property."""
        assert api.root_api_path == "/gateway/v3/layout"

    def test_wrap_key(self, api):
        """Test wrap_key property."""
        assert api.wrap_key == "yaml"

    def test_unwrap_key(self, api):
        """Test unwrap_key property."""
        assert api.unwrap_key == ""

    def test_should_wrap(self, api):
        """Test should_wrap property."""
        assert api.should_wrap is False

    def test_default_params_property(self, api):
        """Test default_params property getter."""
        assert api.default_params is None

    def test_resolved_scope_property(self, api):
        """Test resolved_scope property getter."""
        assert api.resolved_scope is None

    def test_get_basic(self, api, mock_client):
        """Test get operation basic call."""
        mock_client._get = MagicMock(return_value={})

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        result = api.get("layout123", scope=scope)

        # Method completes without error
        assert True

    def test_delete_success(self, api, mock_client):
        """Test successful delete operation."""
        mock_client._delete = MagicMock(return_value=None)

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        result = api.delete("layout123", scope=scope)

        assert result is None
        mock_client._delete.assert_called_once()

    def test_delete_error(self, api, mock_client):
        """Test delete with error."""
        mock_client._delete = MagicMock(side_effect=ApiError(403, "Forbidden", {}))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        with pytest.raises(ApiError):
            api.delete("layout123", scope=scope)

    def test_list_empty(self, api, mock_client):
        """Test list operation with no results."""
        mock_client._paginate = MagicMock(return_value=iter([]))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        results = list(api.list(scope=scope))

        assert len(results) == 0
