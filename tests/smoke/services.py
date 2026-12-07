"""
Smoke test for Services API (service CRUD operations).

Test Coverage:
  - List services (account and project scopes)
  - Get service by identifier
  - Create service with NativeHelm manifests and Docker artifacts
  - Update service
  - Delete service (if cleanup=True)

Scope: Account and Project-level (multi-scope tests)
Fixture Dependency: None for account-level; Organizations, Projects for project-level
"""

SUITE_NAME = "Services"
SUITE_TEST_ID = "SDK_Test_Services"
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.services
# Service configuration with NativeHelm deployment type and Docker artifact
SUITE_CREATE_OBJECT = ServiceCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    description="a test",
    type="NativeHelm",
    manifests=[
        {
            "manifest": {
                "identifier": "manifest",
                "type": "HelmChart",
                "spec": {
                    "store": {
                        "type": "Github",
                        "spec": {
                            "connectorRef": "account.github",
                            "gitFetchType": "Branch",
                            "folderPath": "/",
                            "repoName": "path-to-nowhere",
                            "branch": "main",
                        },
                    },
                    "subChartPath": '\\"\\"',
                    "optionalValuesYaml": False,
                    "skipResourceVersioning": False,
                    "enableDeclarativeRollback": False,
                    "helmVersion": "V3",
                    "fetchHelmChartMetadata": False,
                },
            }
        }
    ],
    artifacts={
        "primary": {
            "primaryArtifactRef": "<+input>",
            "sources": [
                {
                    "spec": {
                        "connectorRef": "account.harnessImage",
                        "imagePath": "nowhere",
                        "tag": "<+input>",
                        "digest": '\\"\\"',
                    },
                    "identifier": "primary",
                    "type": "DockerRegistry",
                }
            ],
        }
    },
)

# Tests are executed across multiple scopes (global_test_scopes covers account and project levels)
OVERRIDE_SCOPES = global_test_scopes
# OVERRIDE_SCOPES = project_test_scopes

LIST_KWARGS = {}
GET_KWARGS = {}
UPDATE_KWARGS = {}
DELETE_KWARGS = {}

print(f"{f' {SUITE_NAME} ':#^40}")

# Iterate through all scopes to test service operations at each level
for level, test_scope in OVERRIDE_SCOPES.items():
    print(f"{SUITE_NAME} == Scope == {level} ==")

    print(f"{SUITE_NAME} -> List")
    for list_resource in [elem for elem in SUITE_TEST_CLASS.list(**LIST_KWARGS, scope=test_scope)]:
        print(f"\t \t -> : {list_resource.identifier}")

    test_create_request = SUITE_CREATE_OBJECT
    # Attempt to get existing service (tests are idempotent)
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
