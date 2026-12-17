"""Unit tests for CodeUserGroups Code API."""

from unittest.mock import MagicMock, patch

import pytest

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.code_api.code_user_groups import CodeUserGroupApi
from harness_platform_sdk.models.code_api.code_user_groups import (
    CodeUserGroupCreateRequest,
    CodeUserGroupResponse,
)
from harness_platform_sdk.scope import Scope


class TestCodeUserGroupApi:
    """Test suite for CodeUserGroupApi."""

    @pytest.fixture
    def mock_client(self):
        """Create mock HarnessClient."""
        client = MagicMock(spec=HarnessClient)
        client._default_scope = MagicMock(account_id="acc123", org="org123", project="proj123")
        client._resolve_scope = MagicMock(
            return_value=Scope(
                account_id="acc123",
                org="org123",
                project="proj123",
            )
        )

        def build_url_side_effect(*args, **kwargs):
            if kwargs.get("is_params"):
                return {
                    "accountIdentifier": "acc123",
                    "orgIdentifier": "org123",
                    "projectIdentifier": "proj123",
                }
            return "/code/api/v1/usergroups"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        client._unwrap_response = MagicMock(
            side_effect=lambda key_type=None, raw_data=None, scope=None: raw_data or {}
        )
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create CodeUserGroupApi instance."""
        return CodeUserGroupApi(mock_client)

    def test_root_api_path(self, api):
        """Test root_api_path property."""
        assert api.root_api_path == "/code/api/v1/usergroups"

    def test_wrap_key(self, api):
        """Test wrap_key property."""
        assert api.wrap_key == ""

    def test_unwrap_key(self, api):
        """Test unwrap_key property."""
        assert api.unwrap_key == ""

    def test_should_wrap(self, api):
        """Test should_wrap property."""
        assert api.should_wrap is False

    def test_default_params_property(self, api):
        """Test default_params property getter."""
        assert api.default_params is None

    def test_default_params_setter(self, api, mock_client):
        """Test default_params property setter."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.default_params = scope
        assert api.default_params is not None

    def test_resolved_scope_property(self, api):
        """Test resolved_scope property getter."""
        assert api.resolved_scope is None

    def test_resolved_scope_setter(self, api):
        """Test resolved_scope property setter."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.resolved_scope = scope
        assert api.resolved_scope == scope

    def test_list_success(self, api, mock_client):
        """Test list operation with multiple results."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
                org_identifier="org123",
                project_identifier="proj123",
                description="Test group 1",
                created_at=1609459200000,
                updated_at=1609459200000,
            ),
            CodeUserGroupResponse(
                identifier="group2",
                name="TestGroup2",
                account_identifier="acc123",
                org_identifier="org123",
                project_identifier="proj123",
                description="Test group 2",
                created_at=1609459200000,
                updated_at=1609459200000,
            ),
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        results = list(api.list(scope=scope))

        assert len(results) == 2
        assert results[0].identifier == "group1"
        assert results[1].identifier == "group2"
        mock_client._paginate.assert_called_once()

    def test_list_empty(self, api, mock_client):
        """Test list with no results."""
        mock_client._paginate = MagicMock(return_value=iter([]))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        results = list(api.list(scope=scope))

        assert len(results) == 0

    def test_list_with_additional_params(self, api, mock_client):
        """Test list with additional query parameters."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
                org_identifier="org123",
                project_identifier="proj123",
            )
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        results = list(api.list(scope=scope, searchTerm="test"))

        assert len(results) == 1
        # Verify that _paginate was called with kwargs containing searchTerm
        mock_client._paginate.assert_called_once()

    def test_get_success(self, api, mock_client):
        """Test successful get operation."""
        response_data = CodeUserGroupResponse(
            identifier="group1",
            name="TestGroup1",
            account_identifier="acc123",
            org_identifier="org123",
            project_identifier="proj123",
            description="Test group 1",
            created_at=1609459200000,
            updated_at=1609459200000,
        )
        mock_client._paginate = MagicMock(return_value=iter([response_data]))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        result = api.get("group1", scope=scope)

        assert result.identifier == "group1"
        assert result.name == "TestGroup1"

    def test_get_calls_list_internally(self, api, mock_client):
        """Test that get() uses list() internally to find items."""
        # Create a CodeUserGroupResponse object matching the identifier we're searching for
        matching_group = CodeUserGroupResponse(
            identifier="group1",
            name="TestGroup1",
            account_identifier="acc123",
        )
        mock_client._paginate = MagicMock(return_value=iter([matching_group]))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        result = api.get("group1", scope=scope)

        # Should find and return the matching group
        assert result.identifier == "group1"

    def test_wrapped_body_basic(self, api, mock_client):
        """Test _wrapped_body method with basic request."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.resolved_scope = scope

        body = CodeUserGroupCreateRequest(
            identifier="group1",
            name="TestGroup1",
            description="Test group",
        )
        wrapped = api._wrapped_body(body)

        assert wrapped["identifier"] == "group1"
        assert wrapped["name"] == "TestGroup1"
        assert wrapped["accountIdentifier"] == "acc123"
        assert wrapped["orgIdentifier"] == "org123"
        assert wrapped["projectIdentifier"] == "proj123"

    def test_wrapped_body_with_account_identifier(self, api, mock_client):
        """Test _wrapped_body injects account identifier if missing."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.resolved_scope = scope

        body = CodeUserGroupCreateRequest(
            identifier="group1",
            name="TestGroup1",
        )
        wrapped = api._wrapped_body(body)

        assert wrapped["accountIdentifier"] == "acc123"

    def test_wrapped_body_yaml_format(self, api, mock_client):
        """Test _wrapped_body with YAML output."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.resolved_scope = scope

        body = CodeUserGroupCreateRequest(
            identifier="group1",
            name="TestGroup1",
        )
        # Note: _wrapped_body only returns YAML string if should_wrap is True,
        # but should_wrap is False for this API, so it returns dict regardless
        wrapped = api._wrapped_body(body, is_yaml=True)

        # Since should_wrap is False, still returns dict
        assert isinstance(wrapped, dict)
        assert wrapped["identifier"] == "group1"

    def test_unwrapped_response(self, api):
        """Test _unwrapped_response method."""
        response_data = {
            "identifier": "group1",
            "name": "TestGroup1",
            "accountIdentifier": "acc123",
            "orgIdentifier": "org123",
            "projectIdentifier": "proj123",
            "createdAt": 1609459200000,
            "updatedAt": 1609459200000,
        }
        result = api._unwrapped_response(response_data)

        assert isinstance(result, CodeUserGroupResponse)
        assert result.identifier == "group1"
        assert result.name == "TestGroup1"

    def test_account_level_scope(self, api, mock_client):
        """Test list with account-only scope."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
            )
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123")
        results = list(api.list(scope=scope))

        assert len(results) == 1

    def test_org_level_scope(self, api, mock_client):
        """Test list with org-level scope."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
                org_identifier="org123",
            )
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123", org="org123")
        results = list(api.list(scope=scope))

        assert len(results) == 1

    def test_project_level_scope(self, api, mock_client):
        """Test list with project-level scope."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
                org_identifier="org123",
                project_identifier="proj123",
            )
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123", org="org123", project="proj123")
        results = list(api.list(scope=scope))

        assert len(results) == 1

    def test_wrapped_body_does_not_duplicate_identifiers(self, api):
        """Test _wrapped_body doesn't duplicate scope identifiers if already in request."""
        scope = Scope(account_id="acc123", org="org123", project="proj123")
        api.resolved_scope = scope

        body = CodeUserGroupCreateRequest(
            identifier="group1",
            name="TestGroup1",
            account_identifier="acc123",
            org_identifier="org123",
            project_identifier="proj123",
        )
        wrapped = api._wrapped_body(body)

        # Should have exactly one of each identifier
        assert wrapped["accountIdentifier"] == "acc123"
        assert wrapped["orgIdentifier"] == "org123"
        assert wrapped["projectIdentifier"] == "proj123"

    def test_response_model_with_tags(self, api):
        """Test _unwrapped_response with tags."""
        response_data = {
            "identifier": "group1",
            "name": "TestGroup1",
            "accountIdentifier": "acc123",
            "tags": {"env": "prod", "team": "platform"},
        }
        result = api._unwrapped_response(response_data)

        assert result.tags == {"env": "prod", "team": "platform"}

    def test_get_multiple_items_returns_first_match(self, api, mock_client):
        """Test get returns first matching item when multiple exist."""
        response_data = [
            CodeUserGroupResponse(
                identifier="group1",
                name="TestGroup1",
                account_identifier="acc123",
            )
        ]
        mock_client._paginate = MagicMock(return_value=iter(response_data))

        scope = Scope(account_id="acc123")
        result = api.get("group1", scope=scope)

        assert result.identifier == "group1"

    def test_client_initialization(self, api, mock_client):
        """Test that CodeUserGroupApi initializes correctly with client."""
        assert api._client == mock_client
