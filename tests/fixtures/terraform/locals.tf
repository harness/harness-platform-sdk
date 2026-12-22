# Shared configuration values used across all fixture resources

locals {
  # Standard tags applied to all provisioned resources for tracking and organization
  # These help identify resources created for SDK testing and trace their origin
  common_tags = {
    "created_by" : "Terraform",
    "plugin_test" : "true",
    "plugin" : "harness-platform-sdk"
  }

  # Convert common_tags map to Harness tag format: ["key:value", ...]
  # Harness requires tags as a list of strings, not a map
  common_tags_tuple = [for k, v in local.common_tags : "${k}:${v}"]

  hierarchy_scoping = [
    {
      name : "account",
      org : null,
      project : null
    },
    {
      name : "org",
      org : harness_platform_organization.core.id,
      project : null
    },
    {
      name : "project",
      org : harness_platform_organization.core.id,
      project : harness_platform_project.core.id
    }
  ]
}
