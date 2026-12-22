"""
Smoke test for ApiTokens API.

Test Coverage:
  - List ApiTokens
  - Get ApiToken by identifier
  - Create ApiToken
  - Update ApiToken
  - Delete ApiToken (if cleanup=True or unit_cleanup=True)

Scope: Project-level (requires org_id and project_id)
Fixture Dependency: Organizations, Projects (Tier 0-1)

Note: This is a generated template. See templates/base_smoke_test.py.j2 for the standard.
"""

valid_from = int(datetime.now(timezone.utc).timestamp() * 1000)  # epoch in ms
valid_to = int(
    (datetime.fromtimestamp(valid_from / 1000) + relativedelta(years=1)).timestamp() * 1000
)

SUITE_NAME = "ApiTokens"
SUITE_TEST_ID = "SDK_Test_ApiToken"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.api_tokens
SUITE_CREATE_OBJECT = ApiTokenCreateServiceAccountRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    description="Smoke Test Validation - Create",
    parent_identifier=global_default_service_account,
    api_key_identifier=global_default_api_key,
    api_key_type="service_account",
    valid_from=valid_from,
    valid_to=valid_to,
)
OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = account_test_scopes
# OVERRIDE_SCOPES = project_test_scopes

DEFAULT_QUERY_KWARGS = {
    "parent_identifier": global_default_service_account,
    "api_key_identifier": global_default_api_key,
    "api_key_type": "service_account",
}
LIST_KWARGS = DEFAULT_QUERY_KWARGS
GET_KWARGS = DEFAULT_QUERY_KWARGS
UPDATE_KWARGS = {}
DELETE_KWARGS = DEFAULT_QUERY_KWARGS

print(f"{f' {SUITE_NAME} ':#^40}")

for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        # client._display_payload(list_resource)
        print(f"\t \t -> : {list_resource.identifier}")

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
