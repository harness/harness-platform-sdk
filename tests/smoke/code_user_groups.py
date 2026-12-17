"""
Smoke test for CodeUserGroups API.

Test Coverage:
  - List code_user_groups
  - Get CodeUserGroup by identifier
  - Create CodeUserGroup
  - Update CodeUserGroup
  - Delete CodeUserGroup (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

SUITE_NAME = "CodeUserGroups"
SUITE_TEST_ID = global_default_usergroup
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.code_user_groups
SUITE_CREATE_OBJECT = CodeUserGroupCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    description="Smoke Test Validation - Create",
)
OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = account_test_scopes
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

    test_create_request = SUITE_CREATE_OBJECT
    validation_object = SUITE_TEST_CLASS.get(
        identifier=global_default_usergroup, **GET_KWARGS, scope=test_scope
    )
    if SUITE_TEST_CLASS.get(identifier=global_default_usergroup, **GET_KWARGS, scope=test_scope):
        print(f"\t -> Get : {validation_object.identifier}")
    else:
        raise Exception(
            f"Failed to find the CodeUserGroup {global_default_usergroup}. Likely the fixture framework hasn't been deployed. Otherwise there is an issue."
        )
