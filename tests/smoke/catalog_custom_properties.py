"""
Smoke test for Catalog Custom Properties API (custom property CRUD operations).

Test Coverage:
  - Get entities by property (metadata.SDK_Validator)
  - Get custom properties for a given entity
  - Create custom property on entity (if not exists)
  - Update custom property value
  - Delete custom property (if cleanup=True)

Scope: Account-level (IDP custom properties tied to global_catalog_entity fixture)
Fixture Dependency: Catalog entities (Tier 3)
Note: This API has limited methods (no list); uses get_by_property and get_by_entity instead
"""

SUITE_NAME = "CatalogCustomProperty"
# Uses global fixture entity for IDP custom properties
SUITE_TEST_ID = global_catalog_entity
SUITE_TEST_NAME = SUITE_TEST_ID.replace("_", " ").capitalize()
SUITE_TEST_CLASS = client.catalog_custom_properties
# Custom property on entity (metadata.SDK_Validator = CREATED)
SUITE_CREATE_OBJECT = CatalogCustomPropertyCreateRequest(
    identifier=SUITE_TEST_ID,
    name=SUITE_TEST_NAME,
    kind="component",
    mode="replace",
    catalog_property="metadata.SDK_Validator",
    value="CREATED",
)

LIST_KWARGS = {}
GET_KWARGS = {"identifier": SUITE_TEST_ID, "kind": "component"}
UPDATE_KWARGS = {}
DELETE_KWARGS = {}

print(f"{f" {SUITE_NAME} ":#^40}")
print(f"{SUITE_NAME} -> List")
print(f"\t \t -> : No List Method")

# Query entities that have the specific custom property
print(f"{SUITE_NAME} -> Get Entities by a given property")
for list_catalog_custom_properties in [
    elem
    for elem in SUITE_TEST_CLASS.get_by_property(
        catalog_property=SUITE_CREATE_OBJECT.catalog_property
    )
]:
    print(
        f"\t \t -> : {list_catalog_custom_properties.identifier} = {list_catalog_custom_properties.value}"
    )

# Retrieve all custom properties for the entity
print(f"{SUITE_NAME} -> Get Properties for a given entity")
validation_object = SUITE_TEST_CLASS.get_by_entity(**GET_KWARGS)
if len(validation_object.properties) >= 1:
    print(f"\t Get -> {validation_object.identifier} has the following custom_properties:")
    for catalog_properties in validation_object.properties:
        print(
            f"\t\t: {catalog_properties["property"]} has the following custom_properties {catalog_properties["value"]}"
        )
    # Update existing property value
    SUITE_CREATE_OBJECT.value = "UPDATED"
    validation_object = SUITE_TEST_CLASS.update(body=SUITE_CREATE_OBJECT, **UPDATE_KWARGS)
    print(
        f"\t -> Updated Entity {validation_object.identifier}: {validation_object.catalog_property} with value {validation_object.value}"
    )

else:
    print(f"\t -> {validation_object.identifier} has no custom_properties")
    # Create if not exists
    validation_object = SUITE_TEST_CLASS.create(SUITE_CREATE_OBJECT)
    print(
        f"\t -> Created Entity {validation_object.identifier}: {validation_object.catalog_property} with value {validation_object.value}"
    )
    # Update after creation
    SUITE_CREATE_OBJECT.value = "RECENTLY_CREATED"
    validation_object = SUITE_TEST_CLASS.update(body=SUITE_CREATE_OBJECT, **UPDATE_KWARGS)
    print(
        f"\t -> Updated Entity {validation_object.identifier}: {validation_object.catalog_property} with value {validation_object.value}"
    )

# Verify property appears in query results
print(f"{SUITE_NAME} -> Get Entities by a given property")
for list_catalog_custom_properties in [
    elem
    for elem in SUITE_TEST_CLASS.get_by_property(
        catalog_property=SUITE_CREATE_OBJECT.catalog_property
    )
]:
    print(
        f"\t \t -> : {list_catalog_custom_properties.identifier} = {list_catalog_custom_properties.value}"
    )

if cleanup:
    SUITE_TEST_CLASS.delete(body=SUITE_CREATE_OBJECT, **DELETE_KWARGS)
    print(
        f"\t -> Delete : CustomProperty {validation_object.catalog_property} from {validation_object.identifier}"
    )
