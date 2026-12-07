## Groups
resource "harness_platform_usergroup" "account_group" {
  identifier  = "PLATFORM_SDK_FIXTURES"
  name        = "PLATFORM_SDK_FIXTURES"
  user_emails = []
}
resource "harness_platform_usergroup" "org_group" {
  identifier  = "PLATFORM_SDK_FIXTURES"
  name        = "PLATFORM_SDK_FIXTURES"
  org_id      = harness_platform_organization.core.id
  user_emails = []
}
resource "harness_platform_usergroup" "project_group" {
  identifier  = "PLATFORM_SDK_FIXTURES"
  name        = "PLATFORM_SDK_FIXTURES"
  org_id      = harness_platform_organization.core.id
  project_id  = harness_platform_project.core.id
  user_emails = []
}

## Roles
resource "harness_platform_roles" "account_role" {
  identifier           = "PLATFORM_SDK_FIXTURES"
  name                 = "PLATFORM_SDK_FIXTURES"
  allowed_scope_levels = ["account"]
  permissions          = []
}
resource "harness_platform_roles" "org_role" {
  identifier           = "PLATFORM_SDK_FIXTURES"
  name                 = "PLATFORM_SDK_FIXTURES"
  org_id               = harness_platform_organization.core.id
  allowed_scope_levels = ["organization"]
  permissions          = []
}
resource "harness_platform_roles" "project_role" {
  identifier           = "PLATFORM_SDK_FIXTURES"
  name                 = "PLATFORM_SDK_FIXTURES"
  org_id               = harness_platform_organization.core.id
  project_id           = harness_platform_project.core.id
  allowed_scope_levels = ["project"]
  permissions          = []
}

## ResourceGroups
resource "harness_platform_resource_group" "account_resource_group" {
  identifier = "PLATFORM_SDK_FIXTURES"
  name       = "PLATFORM_SDK_FIXTURES"
  account_id = data.harness_platform_current_account.this.account_id

  included_scopes {
    filter     = "EXCLUDING_CHILD_SCOPES"
    account_id = data.harness_platform_current_account.this.account_id
  }

  resource_filter {
    include_all_resources = false
  }
}
resource "harness_platform_resource_group" "org_resource_group" {
  identifier = "PLATFORM_SDK_FIXTURES"
  name       = "PLATFORM_SDK_FIXTURES"
  account_id = data.harness_platform_current_account.this.account_id
  org_id     = harness_platform_organization.core.id

  included_scopes {
    filter     = "EXCLUDING_CHILD_SCOPES"
    account_id = data.harness_platform_current_account.this.account_id
    org_id     = harness_platform_organization.core.id
  }

  resource_filter {
    include_all_resources = false
  }
}
resource "harness_platform_resource_group" "project_resource_group" {
  identifier = "PLATFORM_SDK_FIXTURES"
  name       = "PLATFORM_SDK_FIXTURES"
  account_id = data.harness_platform_current_account.this.account_id
  org_id     = harness_platform_organization.core.id
  project_id = harness_platform_project.core.id

  included_scopes {
    filter     = "EXCLUDING_CHILD_SCOPES"
    account_id = data.harness_platform_current_account.this.account_id
    org_id     = harness_platform_organization.core.id
    project_id = harness_platform_project.core.id
  }

  resource_filter {
    include_all_resources = false
  }
}
