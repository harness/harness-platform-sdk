"""
Smoke test for CodePullRequests API.

Test Coverage:
  - List CodePullRequests
  - Get CodePullRequest by identifier
  - Create CodePullRequest
  - Update CodePullRequest
  - Delete CodePullRequest (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

SUITE_NAME = "CodePullRequests"
SUITE_TEST_ID = "SDK_Test_CodePullRequest"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.code_pull_requests
SUITE_CREATE_OBJECT = CodePullRequestCreateRequest(
    identifier=9999,  # Setting this for an absurd number to allow testing to work
    repository_identifier=global_default_repository,
    name=SUITE_TEST_NAME,
    title="Smoke Test Validation - Create",
    description="Smoke Test Validation - Create",
    source_branch="chore/sdk_update",
    target_branch="main",
    state="open",
)
# OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = account_test_scopes
OVERRIDE_SCOPES = project_test_scopes

LIST_KWARGS = {}
GET_KWARGS = {}
UPDATE_KWARGS = {}
DELETE_KWARGS = {}

print(f"{f' {SUITE_NAME} ':#^40}")

for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")
        # client._display_payload(list_resource)

    test_create_request = SUITE_CREATE_OBJECT
    validation_object = SUITE_TEST_CLASS.get_open_by_filter(
        repository_identifier=test_create_request.repository_identifier,
        source_branch=test_create_request.source_branch,
        target_branch=test_create_request.target_branch,
        **GET_KWARGS,
        scope=test_scope,
    )
    # client._display_payload(validation_object)
    if validation_object:
        print(f"\t -> Get : {validation_object.identifier}")
        test_create_request.title = "Smoke Test Validation - Update"
        validation_object = SUITE_TEST_CLASS.update(
            identifier=validation_object.identifier,
            body=test_create_request,
            **UPDATE_KWARGS,
            scope=test_scope,
        )
        print(f"\t -> Updated : {validation_object.identifier}")

    else:
        validation_object = SUITE_TEST_CLASS.create(test_create_request, scope=test_scope)
        print(f"\t -> Created : {validation_object.identifier}")
        validation_object.title = "Smoke Test Validation - Update after create"
        validation_object = SUITE_TEST_CLASS.update(
            identifier=validation_object.identifier,
            body=test_create_request,
            **UPDATE_KWARGS,
            scope=test_scope,
        )
        print(f"\t -> Updated : {validation_object.identifier}")
    print(f"{SUITE_NAME} -> List")
    for validate_method_list in [
        elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)
    ]:
        print(f"\t \t -> : {validate_method_list.identifier}")

    if cleanup:
        SUITE_TEST_CLASS.delete(
            identifier=validation_object.identifier,
            repository_identifier=validation_object.repository_identifier,
            **DELETE_KWARGS,
            scope=test_scope,
        )
        print(f"\t -> Delete : {validation_object.identifier}")
