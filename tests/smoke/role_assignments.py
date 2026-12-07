"""
Smoke test for Role Assignments API (role assignment CRUD operations).

Test Coverage:
  - List role assignments (account and project scopes)
  - Get role assignment by identifier
  - Create role assignment (assign fixture role to fixture user group with scope-specific level)
  - Update role assignment
  - Delete role assignment (if cleanup=True)

Scope: Account and Project-level (multi-scope tests, with scope-specific role references)
Fixture Dependency: Roles, Resource Groups, User Groups (Tier 2)
"""

SUITE_NAME = "RoleAssignments"
SUITE_TEST_ID = "SDK_Test_RoleAssignments"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.role_assignments
# Tests are executed across multiple scopes (global_test_scopes covers account and project levels)
OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = project_test_scopes

LIST_KWARGS = {}
GET_KWARGS = {}
UPDATE_KWARGS = {}
DELETE_KWARGS = {}

print(f"{f' {SUITE_NAME} ':#^40}")

# Iterate through all scopes to test role assignment operations at each level
for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")
    # Role assignment uses fixtures (PLATFORM_SDK_FIXTURES) with scope-specific level
    SUITE_CREATE_OBJECT = RoleAssignmentCreateRequest(
        identifier=SUITE_TEST_ID,
        name=SUITE_TEST_NAME,
        role_identifier="PLATFORM_SDK_FIXTURES",
        resource_group_identifier="PLATFORM_SDK_FIXTURES",
        principal={"identifier": "PLATFORM_SDK_FIXTURES", "type": "USER_GROUP"},
        role_reference={"identifier": "PLATFORM_SDK_FIXTURES", "scopeLevel": level},
    )

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")

    test_create_request = SUITE_CREATE_OBJECT
    # Attempt to get existing role assignment (tests are idempotent)
    validation_object = SUITE_TEST_CLASS.get(
        identifier=test_create_request.identifier, **GET_KWARGS, scope=test_scope
    )
    if validation_object:
        print(f"\t -> Get : {validation_object.identifier}")
        print(validation_object)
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
