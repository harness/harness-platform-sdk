"""
Smoke test for Scorecards API.

Test Coverage:
  - List scorecards
  - Get Scorecard by identifier
  - Create Scorecard
  - Update Scorecard
  - Delete Scorecard (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

SUITE_NAME = "Scorecards"
# SUITE_TEST_ID = "HSF_Resource_Scorecard"
SUITE_TEST_ID = "SDK_Test_Scorecard"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.scorecards
SUITE_CREATE_OBJECT = ScorecardCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    description="Smoke Test Validation - Create",
    scorecard_filter={"kind": "resource", "type": "sdk_test", "scopes": ["account.*"]},
    weightage_strategy="EQUAL_WEIGHTS",
    percentage=100,
    scorecard_checks=[
        {
            "identifier": "__HARNESS__ff13378c-eaeb-4568-a6de-1fda0ac20d6a",
            "name": "Spec owner exists",
            "weightage": 1,
            "custom": "false",
        }
    ],
    published=True,
)
# OVERRIDE_SCOPES = global_test_scopes
OVERRIDE_SCOPES = account_test_scopes
# OVERRIDE_SCOPES = project_test_scopes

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
    validation_object = SUITE_TEST_CLASS.get(
        identifier=test_create_request.identifier, **GET_KWARGS, scope=test_scope
    )
    # client._display_payload(validation_object)
    if validation_object:
        print(f"\t -> Get : {validation_object.identifier}")
        test_create_request.description = "Smoke Test Validation - Update"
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
