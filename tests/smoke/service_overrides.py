"""
Smoke test for Service Overrides API (service override CRUD operations).

Test Coverage:
  - List service overrides (filtered by override_type="ENV_GLOBAL_OVERRIDE")
  - Get service override by identifier (environment-scoped)
  - Create service override (ENV_GLOBAL_OVERRIDE type with variables)
  - Update service override
  - Delete service override (if cleanup=True)

Scope: Project-level (environment-scoped via global_default_environment_id fixture)
Fixture Dependency: Environments (Tier 1)
"""

SUITE_NAME = "ServiceOverrides"
SUITE_TEST_ID = "SDK_Test_ServiceOverrides"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.service_overrides
# Environment-level global override with service variables
SUITE_CREATE_OBJECT = ServiceCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    environment_identifier=global_default_environment_id,
    variables=[{"name": "this", "type": "String", "value": "is_it"}],
    type="ENV_GLOBAL_OVERRIDE",
)

# Service overrides are scoped to environment and filtered by override_type
LIST_KWARGS = {"override_type": "ENV_GLOBAL_OVERRIDE"}
GET_KWARGS = {"environment_identifier": global_default_environment_id}

print(f"{f" {SUITE_NAME} ":#^40}")
print(f"{SUITE_NAME} -> List")
for validate_method_list in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS)]:
    print(f"\t \t -> : {validate_method_list.identifier}")

test_create_request = SUITE_CREATE_OBJECT
# Attempt to get existing service override (tests are idempotent)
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
    SUITE_TEST_CLASS.delete(identifier=validation_object.identifier)
    print(f"\t -> Delete : {validation_object.identifier}")
