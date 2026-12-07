"""
Smoke test for Workspace Variables API (workspace variable CRUD operations).

Test Coverage:
  - List workspace variables (workspace-scoped, filtered by kind="tf")
  - Get workspace variable by identifier
  - Create workspace variable (Terraform variable, string type)
  - Update workspace variable
  - Delete workspace variable (if cleanup=True)

Scope: Project-level (workspace-scoped via global_project_workspace fixture)
Fixture Dependency: Workspaces (Tier 3)
"""

SUITE_NAME = "WorkspaceVariables"
SUITE_TEST_ID = "SDK_Test_WorkspaceVariables"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.workspace_variables
# Terraform variable (kind="tf") for workspace (string type with simple value)
SUITE_CREATE_OBJECT = WorkspaceVariableCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    workspace_identifier=global_project_workspace,
    value="Simple Test",
    value_type="string",
    kind="tf",
)

# All workspace variable operations require workspace_identifier and kind scope
LIST_KWARGS = {"workspace_identifier": global_project_workspace}
GET_KWARGS = {"workspace_identifier": global_project_workspace, "kind": SUITE_CREATE_OBJECT.kind}
DELETE_KWARGS = {"workspace_identifier": global_project_workspace, "kind": "tf"}

print(f"{f" {SUITE_NAME} ":#^40}")
print(f"{SUITE_NAME} -> List")
for validate_method_list in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS)]:
    print(f"\t \t -> : {validate_method_list.identifier}")

test_create_request = SUITE_CREATE_OBJECT
# Attempt to get existing workspace variable (tests are idempotent)
validation_object = SUITE_TEST_CLASS.get(identifier=test_create_request.identifier, **GET_KWARGS)
if validation_object:
    print(f"\t -> Get : {validation_object.identifier}")
    test_create_request.description = "Smoke Test Validation - Update"
    validation_object = SUITE_TEST_CLASS.update(
        identifier=validation_object.identifier, body=test_create_request
    )
    print(f"\t -> Updated : {validation_object.identifier}")

else:
    # Create if not found
    validation_object = SUITE_TEST_CLASS.create(test_create_request)
    print(f"\t -> Created : {validation_object.identifier}")
    validation_object.description = "Smoke Test Validation - Update after create"
    validation_object = SUITE_TEST_CLASS.update(
        identifier=validation_object.identifier, body=test_create_request
    )
    print(f"\t -> Updated : {validation_object.identifier}")
print(f"{SUITE_NAME} -> List")
for validate_method_list in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS)]:
    print(f"\t \t -> : {validate_method_list.identifier}")

if cleanup:
    SUITE_TEST_CLASS.delete(identifier=validation_object.identifier, **DELETE_KWARGS)
    print(f"\t -> Delete : {validation_object.identifier}")
