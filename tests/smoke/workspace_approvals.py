"""
Smoke test for Workspace Approvals API (workspace approval CRUD operations).

Test Coverage:
  - List workspace approvals (filtered by workspace_identifier and status="pending")
  - Get workspace approval by identifier
  - Create workspace approval (approved status with actioner details)
  - Update workspace approval
  - Delete workspace approval (if cleanup=True)

Scope: Project-level (workspace-scoped via global_project_workspace fixture)
Fixture Dependency: Workspaces (Tier 3)
"""

SUITE_NAME = "WorkspaceApprovals"
SUITE_TEST_ID = "SDK_Test_WorkspaceApprovals"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.workspace_approvals
# Workspace approval with approved status and actioner information
SUITE_CREATE_OBJECT = WorkspaceApprovalCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    status="approved",
    actioned_by="Harness SCOE Team",
    actioned_by_email="harness_scoe@scoe.harness.lab",
)

# All workspace approval operations require workspace_identifier; list filtered by status="pending"
LIST_KWARGS = {"workspace_identifier": global_project_workspace, "status": "pending"}
GET_KWARGS = {"workspace_identifier": global_project_workspace}
DELETE_KWARGS = {"workspace_identifier": global_project_workspace}

print(f"{f" {SUITE_NAME} ":#^40}")
print(f"{SUITE_NAME} -> List")
for validate_method_list in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS)]:
    print(f"\t \t -> : {validate_method_list.identifier}")

test_create_request = SUITE_CREATE_OBJECT
# Attempt to get existing workspace approval (tests are idempotent)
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
