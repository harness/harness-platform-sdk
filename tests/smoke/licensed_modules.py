"""
Smoke test for LicensedModules API.

Test Coverage:
  - List LicensedModules
  - Get LicensedModules by identifier
  - Create LicensedModules
  - Update LicensedModules
  - Delete LicensedModules (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

SUITE_NAME = "LicensedModules"
SUITE_TEST_ID = "SDK_Test_LicensedModules"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.licensed_modules
# SUITE_CREATE_OBJECT = LicensedModulesCreateRequest(
#     identifier=SUITE_TEST_ID,
#     name=SUITE_TEST_NAME,
#     description="Smoke Test Validation - Create",
# )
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
        # client._display_payload(list_resource)
        print(f"\t \t -> : {list_resource}")

    # test_create_request = SUITE_CREATE_OBJECT
    validation_object = SUITE_TEST_CLASS.is_licensed(
        identifier="CI", **GET_KWARGS, scope=test_scope
    )
    print(f"\t Module 'CI' is licensed -> : {validation_object}")
