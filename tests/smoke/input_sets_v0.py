"""
Smoke test for Input Sets V0 API (input set CRUD operations).

Test Coverage:
  - List input sets (project-level, scoped to default_list_pipeline)
  - Get input set by identifier
  - Create input set with variables
  - Update input set
  - Delete input set (if cleanup=True)

Scope: Project-level (requires org_id, project_id, and pipeline_identifier)
Fixture Dependency: Organizations, Projects, Pipelines (Tier 0-1)
"""

SUITE_NAME = "InputSetV0"
SUITE_TEST_ID = "SDK_Test_InputSetV0"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.input_sets_v0
# Input set tied to a specific pipeline (global_project_pipeline_id)
SUITE_CREATE_OBJECT = InputSetV0CreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    pipeline_identifier=global_project_pipeline_id,
    description="a test",
    variables=[
        {
            "name": "test",
            "type": "String",
            "description": "",
            "required": False,
            "value": "<+input>",
        }
    ],
)

# Input sets are project-scoped; restricted to project_test_scopes
# OVERRIDE_SCOPES = global_test_scopes
OVERRIDE_SCOPES = project_test_scopes

# All input set operations require pipeline_identifier scope
LIST_KWARGS = {"pipeline_identifier": global_project_pipeline_id}
GET_KWARGS = {"pipeline_identifier": global_project_pipeline_id}
UPDATE_KWARGS = {}
DELETE_KWARGS = {"pipeline_identifier": global_project_pipeline_id}

print(f"{f' {SUITE_NAME} ':#^40}")

# Project-scoped test for input sets
for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")

    test_create_request = SUITE_CREATE_OBJECT
    # Attempt to get existing input set (tests are idempotent)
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
