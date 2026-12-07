"""
Smoke test for Workspaces API (workspace CRUD operations).

Test Coverage:
  - List workspaces (project-level)
  - Get workspace by identifier
  - Create workspace (OpenTofu provisioner, GitHub repository with API credentials)
  - Update workspace
  - Delete workspace (if cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Connectors, Secrets (Tier 1)
"""

SUITE_NAME = "Workspaces"
SUITE_TEST_ID = "SDK_Test_Workspaces"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.workspaces
# OpenTofu workspace with GitHub repository connector and secret-based authentication
SUITE_CREATE_OBJECT = WorkspaceCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    description="a test",
    provisioner="opentofu",
    repository="goodrum-harness/terraform-provider-harness",
    repository_connector=global_project_connector,
    repository_branch="main",
    repository_path="examples/resources/harness_platform_organization",
    environment_variables={
        "HARNESS_ACCOUNT_ID": {
            "key": "HARNESS_ACCOUNT_ID",
            "value": client._config.account_id,
            "value_type": "string",
        },
        "HARNESS_PLATFORM_API_KEY": {
            "key": "HARNESS_PLATFORM_API_KEY",
            "value": global_project_secret,
            "value_type": "secret",
        },
    },
    terraform_variables={
        "HARNESS_ENDPOINT": {
            "key": "HARNESS_ENDPOINT",
            "value": client._config.base_url,
            "value_type": "string",
        },
    },
)
# Workspaces are project-scoped; restricted to project_test_scopes
# OVERRIDE_SCOPES = global_test_scopes
OVERRIDE_SCOPES = project_test_scopes

LIST_KWARGS = {}
GET_KWARGS = {}
UPDATE_KWARGS = {}
DELETE_KWARGS = {}

print(f"{f' {SUITE_NAME} ':#^40}")

# Project-scoped test for workspaces
for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")

    test_create_request = SUITE_CREATE_OBJECT
    # Attempt to get existing workspace (tests are idempotent)
    validation_object = SUITE_TEST_CLASS.get(
        identifier=test_create_request.identifier, **GET_KWARGS, scope=test_scope
    )
    if validation_object:
        print(f"\t -> Get : {validation_object.identifier}")
        test_create_request.description = "Smoke Test Validation - Update"
        validation_object = SUITE_TEST_CLASS.update(
            identifier=validation_object.identifier, body=test_create_request, scope=test_scope
        )
        print(f"\t -> Updated : {validation_object.identifier}")

    else:
        # Create if not found
        validation_object = SUITE_TEST_CLASS.create(test_create_request, scope=test_scope)
        print(f"\t -> Created : {validation_object.identifier}")
        validation_object.description = "Smoke Test Validation - Update after create"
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
            identifier=validation_object.identifier, **DELETE_KWARGS, scope=test_scope
        )
        print(f"\t -> Delete : {validation_object.identifier}")
