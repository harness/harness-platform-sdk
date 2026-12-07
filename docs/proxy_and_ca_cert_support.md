# Proxy and CA Certificate Support

The Harness Platform SDK now supports HTTP/HTTPS proxies and custom CA certificates for secure environments, corporate networks, and internal PKI scenarios.

## Proxy Configuration

### Via Environment Variables

The SDK automatically reads proxy settings from standard environment variables (checked in priority order):

```bash
# For HTTPS/HTTP traffic
export HTTPS_PROXY=http://proxy.corp:8080
# or
export HTTP_PROXY=http://proxy.corp:8080

# With authentication
export HTTPS_PROXY=http://user:password@proxy.corp:8080
```

**Priority order:**
1. `HTTPS_PROXY` (uppercase)
2. `https_proxy` (lowercase)
3. `HTTP_PROXY` (uppercase)
4. `http_proxy` (lowercase)

### Via Explicit Configuration

```python
from harness_platform_sdk import HarnessClient

# Option 1: Via constructor kwarg
client = HarnessClient(
    api_key="your_api_key",
    account_id="your_account_id",
    proxy="http://user:password@proxy.corp:8080"
)

# Option 2: Via explicit config
from harness_platform_sdk import HarnessConfig

config = HarnessConfig(
    api_key="your_api_key",
    account_id="your_account_id",
    proxy="http://user:password@proxy.corp:8080"
)
client = HarnessClient(config=config)
```

### NO_PROXY Support

The SDK respects the standard `NO_PROXY` environment variable to bypass the proxy for specific hosts:

```bash
# Bypass proxy for app.harness.io
export NO_PROXY=app.harness.io

# Multiple hosts
export NO_PROXY=app.harness.io,internal.corp,*.local
```

## CA Certificate Support

### Via Environment Variables

```bash
# Path to custom CA certificate
export REQUESTS_CA_BUNDLE=/etc/ssl/certs/custom-ca.crt

# Or use SSL_CERT_FILE (fallback)
export SSL_CERT_FILE=/etc/ssl/certs/custom-ca.crt
```

**Priority order:**
1. `REQUESTS_CA_BUNDLE` env var
2. `SSL_CERT_FILE` env var
3. System default CA bundle (certifi)

### Via Explicit Configuration

```python
from harness_platform_sdk import HarnessConfig, HarnessClient

config = HarnessConfig(
    api_key="your_api_key",
    account_id="your_account_id",
    ca_cert="/path/to/custom-ca.crt"
)
client = HarnessClient(config=config)
```

## Disabling SSL Verification

**⚠️ Warning: Only use in development/testing environments**

```python
from harness_platform_sdk import HarnessConfig, HarnessClient

config = HarnessConfig(
    api_key="your_api_key",
    account_id="your_account_id",
    verify_ssl=False  # Disables CA verification
)
client = HarnessClient(config=config)
```

## Client Certificate Authentication (mTLS)

For mutual TLS authentication:

```python
from harness_platform_sdk import HarnessConfig, HarnessClient

config = HarnessConfig(
    api_key="your_api_key",
    account_id="your_account_id",
    cert_file="/path/to/client.crt",
    key_file="/path/to/client.key"
)
client = HarnessClient(config=config)
```

## X509 Certificate Strictness

For environments with non-standard X509 certificates (e.g., some corporate CAs):

```bash
# Disable strict X509 verification (Python 3.13+)
export SSL_VERIFY_X509_STRICT=false
```

## Complete Example

```python
from harness_platform_sdk import HarnessConfig, HarnessClient

# Configure for corporate environment with proxy and custom CA
config = HarnessConfig(
    api_key="your_api_key",
    account_id="your_account_id",
    base_url="https://harness.corp/",
    proxy="http://proxy.corp:8080",
    ca_cert="/etc/ssl/certs/corporate-ca.crt",
    verify_ssl=True
)

with HarnessClient(config=config) as client:
    orgs = client.organizations.list_organizations()
```

## Troubleshooting

### Certificate Verification Errors

If you get SSL certificate verification errors:

1. **Verify the CA certificate path:**
   ```bash
   ls -la /path/to/ca.crt
   openssl x509 -in /path/to/ca.crt -text -noout
   ```

2. **Check if the certificate is in PEM format:**
   ```bash
   file /path/to/ca.crt
   # Should output: PEM certificate
   ```

3. **Try with verification disabled (for testing):**
   ```python
   config = HarnessConfig(..., verify_ssl=False)
   ```

### Proxy Connection Issues

1. **Verify proxy connectivity:**
   ```bash
   curl -x http://proxy.corp:8080 -v https://app.harness.io
   ```

2. **Check proxy authentication:**
   ```bash
   export HTTPS_PROXY=http://user:pass@proxy.corp:8080
   ```

3. **Check NO_PROXY settings:**
   ```bash
   # Make sure your target host is not in NO_PROXY
   echo $NO_PROXY
   ```

## Configuration Priority

When multiple configuration methods are used, they're applied in this order (later overrides earlier):

1. Environment variables (HTTPS_PROXY, REQUESTS_CA_BUNDLE, etc.)
2. HarnessConfig constructor fields
3. HarnessClient constructor kwargs (proxy, base_url)
