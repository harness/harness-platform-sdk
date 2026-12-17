"""
Smoke test for IdpLayout API.

Test Coverage:
  - List IdpLayouts
  - Get IdpLayout by identifier
  - Create IdpLayout
  - Update IdpLayout
  - Delete IdpLayout (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

SUITE_NAME = "IdpLayout"
# SUITE_TEST_ID = "resource-hsf_workspace"
SUITE_TEST_ID = "SDK_Test_IdpLayout"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.idp_layouts
SUITE_CREATE_OBJECT = IdpLayoutCreateRequest(
    name=SUITE_TEST_ID,
    display_name=SUITE_TEST_NAME,
    description="Smoke Test Validation - Create",
    entity_kind="resource",
    entity_type="sdk_test",
    layout_type="EntityLayout",
    layout_tabs=[
        {
            "name": "Overview",
            "path": "/",
            "title": "Overview",
            "contents": [{"component": "EntityOrphanWarning"}],
        }
    ],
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
        print(f"\t \t -> : {list_resource.name} = {list_resource.entity_type}")

    test_create_request = SUITE_CREATE_OBJECT
    validation_object = SUITE_TEST_CLASS.get(
        identifier=test_create_request.name, **GET_KWARGS, scope=test_scope
    )
    # client._display_payload(validation_object)
    if validation_object:
        print(f"\t -> Get : {validation_object.identifier}")
        test_create_request.description = "Smoke Test Validation - Update"
        validation_object = SUITE_TEST_CLASS.update(
            body=test_create_request, **UPDATE_KWARGS, scope=test_scope
        )
        print(f"\t -> Updated : {validation_object.identifier}")
    else:
        validation_object = SUITE_TEST_CLASS.create(test_create_request, scope=test_scope)
        # client._display_payload(validation_object)
        print(f"\t -> Created : {validation_object.identifier}")
        validation_object.description = "Smoke Test Validation - Update after create"
        validation_object = SUITE_TEST_CLASS.update(
            body=test_create_request, **UPDATE_KWARGS, scope=test_scope
        )
        print(f"\t -> Updated : {validation_object.identifier}")
    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.name} = {list_resource.entity_type}")

    if cleanup:
        SUITE_TEST_CLASS.delete(test_create_request, **DELETE_KWARGS, scope=test_scope)
        print(f"\t -> Delete : {validation_object.identifier}")
