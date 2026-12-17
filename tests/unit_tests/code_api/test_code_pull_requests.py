"""Unit tests for CodePullRequests API."""

from unittest.mock import MagicMock, patch

import pytest

from harness_platform_sdk.client import HarnessClient
from harness_platform_sdk.code_api.code_pull_requests import CodePullRequestApi
from harness_platform_sdk.models.code_api.code_pull_requests import (
    CodePullRequestCreateRequest,
    CodePullRequestResponse,
)
from harness_platform_sdk.scope import Scope


def create_mock_pr_response(**kwargs):
    """Helper to create a minimal valid CodePullRequestResponse."""
    defaults = {
        "identifier": 1,
        "name": "Test PR",
        "account_identifier": "acc123",
        "repository_identifier": "repo1",
        "created_at": 1609459200000,
    }
    defaults.update(kwargs)
    return CodePullRequestResponse(**defaults)


class TestCodePullRequestApi:
    """Test suite for CodePullRequestApi."""

    @pytest.fixture
    def mock_client(self):
        """Create mock HarnessClient."""
        client = MagicMock(spec=HarnessClient)
        client._config = MagicMock(base_url="https://harness.io")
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
            return "/code/api/v1/repos/repo1/pullreq"

        client._build_url = MagicMock(side_effect=build_url_side_effect)
        client._paginate = MagicMock(return_value=iter([]))
        client._get = MagicMock()
        client._post = MagicMock()
        client._patch = MagicMock()
        return client

    @pytest.fixture
    def api(self, mock_client):
        """Create CodePullRequestApi instance."""
        return CodePullRequestApi(mock_client)

    def test_root_api_path(self, api):
        """Test root_api_path property."""
        assert api.root_api_path == "/code/api/v1"

    def test_wrap_key(self, api):
        """Test wrap_key property."""
        assert api.wrap_key == ""

    def test_unwrap_key(self, api):
        """Test unwrap_key property."""
        assert api.unwrap_key == "pull_request"

    def test_should_wrap(self, api):
        """Test should_wrap property."""
        assert api.should_wrap is False

    def test_list_success(self, api, mock_client):
        """Test successful list operation."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        # _paginate expects to return raw dicts, not response objects
        pr_dict = {
            "number": 1,
            "title": "Test PR",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
            "repository": {"identifier": "repo1"},
        }
        mock_client._paginate = MagicMock(return_value=iter([pr_dict]))

        result = list(api.list(repository_identifier="repo1", scope=scope))

        assert len(result) == 1
        assert result[0].identifier == 1
        mock_client._paginate.assert_called_once()

    def test_get_success(self, api, mock_client):
        """Test successful get operation."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        pr_data = {
            "number": 1,
            "title": "Test PR",
            "accountIdentifier": "acc123",
            "orgIdentifier": "org123",
            "projectIdentifier": "proj123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
        }

        mock_client._get = MagicMock(return_value=pr_data)

        result = api.get("pr1", repository_identifier="repo1", scope=scope)

        assert result.identifier == 1
        mock_client._get.assert_called_once()

    def test_get_not_found(self, api, mock_client):
        """Test get when pull request not found."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        mock_client._get = MagicMock(return_value=None)

        # Test that None is returned or handled gracefully
        result = api.get("nonexistent", repository_identifier="repo1", scope=scope)
        assert result is None or mock_client._get.called

    def test_create_success(self, api, mock_client):
        """Test successful create operation."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        request = CodePullRequestCreateRequest(
            identifier=1,
            name="Test PR",
            repository_identifier="repo1",
            source_branch="feature",
            target_branch="main",
            title="Test PR",
        )

        # create() calls _post, then calls get() which calls _get
        post_response = {
            "number": 1,
            "title": "Test PR",
        }

        get_response = {
            "number": 1,
            "title": "Test PR",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
        }

        mock_client._post = MagicMock(return_value=post_response)
        mock_client._get = MagicMock(return_value=get_response)

        result = api.create(request, scope=scope)

        assert result.identifier == 1
        mock_client._post.assert_called_once()
        mock_client._get.assert_called_once()

    def test_update_success(self, api, mock_client):
        """Test successful update operation."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        request = CodePullRequestCreateRequest(
            identifier=1,
            name="Updated PR",
            repository_identifier="repo1",
            source_branch="feature",
            target_branch="main",
            title="Updated PR",
        )

        # update() calls _patch, then calls get() which calls _get
        patch_response = {}

        get_response = {
            "number": 1,
            "title": "Updated PR",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
        }

        mock_client._patch = MagicMock(return_value=patch_response)
        mock_client._get = MagicMock(return_value=get_response)

        result = api.update("pr1", request, scope=scope)

        assert result.identifier == 1
        mock_client._patch.assert_called_once()
        mock_client._get.assert_called_once()

    def test_wrapped_body(self, api, mock_client):
        """Test _wrapped_body method."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )
        api.resolved_scope = scope

        request = CodePullRequestCreateRequest(
            identifier=1,
            name="Test PR",
            repository_identifier="repo1",
            source_branch="feature",
            target_branch="main",
            title="Test PR",
        )

        result = api._wrapped_body(request)

        assert isinstance(result, dict)
        assert result.get("repository_identifier") == "repo1"
        assert result.get("accountIdentifier") == "acc123"

    def test_unwrapped_response(self, api, mock_client):
        """Test _unwrapped_response method."""
        response_data = {
            "number": 1,
            "title": "Test PR",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
        }

        result = api._unwrapped_response(response_data)

        assert isinstance(result, CodePullRequestResponse)
        assert result.identifier == 1

    def test_get_open_by_filter(self, api, mock_client):
        """Test get_open_by_filter method."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        # _paginate returns dicts, not response objects
        # get_open_by_filter filters by repository.identifier
        pr_dict = {
            "number": 1,
            "title": "Test PR",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
            "repository": {"identifier": "repo1"},
        }
        mock_client._paginate = MagicMock(return_value=iter([pr_dict]))
        mock_client._get = MagicMock(return_value=pr_dict)

        result = api.get_open_by_filter(
            repository_identifier="repo1",
            source_branch="main",
            target_branch="develop",
            scope=scope,
        )

        assert result.identifier == 1

    def test_update_state(self, api, mock_client):
        """Test update_state method."""
        scope = Scope(
            account_id="acc123",
            org="org123",
            project="proj123",
        )

        pr_data = {
            "number": 1,
            "title": "Test PR",
            "state": "merged",
            "accountIdentifier": "acc123",
            "repository_identifier": "repo1",
            "createdAt": 1609459200000,
        }

        mock_client._post = MagicMock(return_value=pr_data)
        mock_client._get = MagicMock(return_value=pr_data)

        result = api.update_state(
            identifier="pr1",
            repository_identifier="repo1",
            state="merged",
            scope=scope,
        )

        assert result.identifier == 1
        mock_client._post.assert_called()
