Module harness_platform_sdk.config
==================================
Harness SDK configuration.

HarnessConfig holds all configuration needed for the SDK client.
API keys and credentials are never exposed in __repr__ or error messages.

Classes
-------

`HarnessConfig(**data: Any)`
:   Configuration for HarnessClient.
    
    Attributes:
        api_key: Harness API key for authentication.
        account_id: Harness account identifier.
        base_url: Base URL for Harness API (default: https://app.harness.io).
        timeout: Request timeout in seconds (default: 30.0).
        max_retries: Maximum number of connection retries (default: 3).
        retry_status_codes: HTTP status codes to retry on (default: [429, 503]).
        retry_enabled: Whether to retry failed requests (default: True).
        verify_ssl: Whether to verify SSL certificates (default: True).
        proxy: HTTP/HTTPS proxy URL (reads from HTTPS_PROXY/HTTP_PROXY env if not set).
        ca_cert: Path to CA certificate file (reads from REQUESTS_CA_BUNDLE env if not set).
        cert_file: Path to client certificate file for mTLS (default: None).
        key_file: Path to client key file for mTLS (default: None).
    
    Create a new model by parsing and validating input data from keyword arguments.
    
    Raises [`ValidationError`][pydantic_core.ValidationError] if the input data cannot be
    validated to form a valid model.
    
    `self` is explicitly positional-only to allow `self` as a field name.

    ### Ancestors (in MRO)

    * pydantic.main.BaseModel

    ### Class variables

    `account_id: str`
    :   The type of the None singleton.

    `api_key: str`
    :   The type of the None singleton.

    `base_url: str`
    :   The type of the None singleton.

    `ca_cert: str | None`
    :   The type of the None singleton.

    `cert_file: str | None`
    :   The type of the None singleton.

    `key_file: str | None`
    :   The type of the None singleton.

    `max_retries: int`
    :   The type of the None singleton.

    `model_config`
    :   The type of the None singleton.

    `proxy: str | None`
    :   The type of the None singleton.

    `retry_enabled: bool`
    :   The type of the None singleton.

    `retry_status_codes: list[int]`
    :   The type of the None singleton.

    `timeout: float`
    :   The type of the None singleton.

    `verify_ssl: bool`
    :   The type of the None singleton.

    ### Methods

    `load_yaml(self, file_path: str) ‑> Any`
    :   Load and parse YAML file.

    `merge_duplicates(self, items, key='name')`
    :   Merge duplicate items by key, combining values.

    `validate_boolean(self, key_name: str, key_value: str) ‑> bool`
    :   Validate and convert string to boolean.
        
        Args:
            key_name: Environment variable name (for error message context)
            key_value: String value to validate ("true" or "false", case-insensitive)
        
        Returns:
            bool: True if value is "true", False if value is "false"
        
        Raises:
            HarnessConfigException: If value is neither "true" nor "false"
        
        Example:
            >>> config = HarnessConfig.__new__(HarnessConfig)
            >>> config.validate_boolean("PLUGIN_DEBUG_MODE", "true")
            True
            >>> config.validate_boolean("PLUGIN_DEBUG_MODE", "false")
            False
            >>> config.validate_boolean("PLUGIN_DEBUG_MODE", "TRUE")
            True

    `validate_env_has_value(self, key_name: str) ‑> bool`
    :   Validate and return boolean if ENV has actual value.
        
        Args:
            key_name: Environment variable name (for error message context)
        
        Returns:
            bool: True if key has a valid value, False if key is unset or null

    `validate_manadatory_envs(self, mandatory_envs: List[str]) ‑> None`
    :   Validate that all mandatory environment variables are set.
        
        Args:
            mandatory_envs: List of environment variable names to check
        
        Raises:
            HarnessConfigException: If any environment variable is missing or empty

`HarnessConfigException(*args, **kwargs)`
:   Custom error handler for configuration exceptions.
    
    Example:
        >>> try:
        ...     raise HarnessConfigException("Missing required API key")
        ... except HarnessConfigException as e:
        ...     print(f"Error: {e}")
        Error: Missing required API key

    ### Ancestors (in MRO)

    * builtins.Exception
    * builtins.BaseException