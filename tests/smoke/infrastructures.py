"""
Smoke test for Infrastructures API (infrastructure CRUD operations).

Test Coverage:
  - List infrastructures (account and project scopes, environment-scoped)
  - Get infrastructure by identifier
  - Create infrastructure (KubernetesDirect type, scoped to default_list_environment)
  - Update infrastructure
  - Delete infrastructure (if cleanup=True)

Scope: Account and Project-level (multi-scope tests, tied to specific environment)
Fixture Dependency: Environments; Organizations, Projects for project-level
"""

SUITE_NAME = "Infrastructures"
SUITE_TEST_ID = "SDK_Test_Infrastructures"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.infrastructures
# Kubernetes infrastructure tied to a specific environment (global_default_environment_id)
SUITE_CREATE_OBJECT = InfrastructureCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    environment_identifier=global_default_environment_id,
    description="a test",
    type="KubernetesDirect",
    deployment_type="Kubernetes",
    spec={
        "connectorRef": "<+input>",
        "namespace": "<+input>",
        "releaseName": "release-<+INFRA_KEY_SHORT_ID>",
    },
    allow_simultaneous_deployments=True,
)

# Tests are executed across multiple scopes (global_test_scopes covers account and project levels)
OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = project_test_scopes

# All infrastructure operations require environment_identifier scope
LIST_KWARGS = {"environment_identifier": global_default_environment_id}
GET_KWARGS = {"environment_identifier": global_default_environment_id}
UPDATE_KWARGS = {}
DELETE_KWARGS = {"environment_identifier": global_default_environment_id}

print(f"{f' {SUITE_NAME} ':#^40}")

# Iterate through all scopes to test infrastructure operations at each level
for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")

    test_create_request = SUITE_CREATE_OBJECT
    # Attempt to get existing infrastructure (tests are idempotent)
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
