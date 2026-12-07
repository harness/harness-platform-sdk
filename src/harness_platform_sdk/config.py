"""Harness SDK configuration.

HarnessConfig holds all configuration needed for the SDK client.
API keys and credentials are never exposed in __repr__ or error messages.
"""

from os import environ
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field


def _proxy_from_env() -> str | None:
    """Read proxy URL from environment variables in priority order.

    Priority: HTTPS_PROXY > https_proxy > HTTP_PROXY > http_proxy
    """
    return (
        environ.get("HTTPS_PROXY")
        or environ.get("https_proxy")
        or environ.get("HTTP_PROXY")
        or environ.get("http_proxy")
        or None
    )


def _ca_cert_from_env() -> str | None:
    """Read CA certificate path from environment.

    Priority: REQUESTS_CA_BUNDLE > SSL_CERT_FILE
    """
    return environ.get("REQUESTS_CA_BUNDLE") or None


class HarnessConfig(BaseModel):
    """Configuration for HarnessClient.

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
    """

    api_key: str
    account_id: str
    base_url: str = "https://app.harness.io"
    timeout: float = 30.0
    max_retries: int = 3
    retry_status_codes: list[int] = [429, 503]
    retry_enabled: bool = True
    verify_ssl: bool = True
    proxy: str | None = Field(default_factory=_proxy_from_env)
    ca_cert: str | None = Field(default_factory=_ca_cert_from_env)
    cert_file: str | None = None
    key_file: str | None = None

    model_config = ConfigDict(frozen=False)

    def __repr__(self) -> str:
        """Return representation with redacted API key and proxy credentials."""
        proxy_repr = None
        if self.proxy:
            # Redact credentials from proxy URL
            parsed = urlsplit(self.proxy)
            if parsed.username or parsed.password:
                # Reconstruct URL with *** for userinfo
                # netloc includes userinfo, so build from components
                netloc_no_userinfo = parsed.hostname or ""
                if parsed.port:
                    netloc_no_userinfo += f":{parsed.port}"
                proxy_repr = f"{parsed.scheme}://***@{netloc_no_userinfo}{parsed.path}"
            else:
                proxy_repr = self.proxy

        return (
            f"HarnessConfig(api_key='***', account_id={self.account_id!r}, "
            f"base_url={self.base_url!r}, timeout={self.timeout}, "
            f"max_retries={self.max_retries}, retry_enabled={self.retry_enabled}, "
            f"proxy={proxy_repr!r})"
        )

    def merge_duplicates(self, items, key="name"):
        """Merge duplicate items by key, combining values."""
        merged = {}
        order = []

        for item in items:
            k = item.get(key)
            if k not in merged:
                merged[k] = dict(item)
                order.append(k)
            else:
                existing = merged[k]
                for field, value in item.items():
                    # fill in fields that are missing entirely
                    if field not in existing:
                        existing[field] = value
                    # or overwrite if existing is None and new value isn't
                    elif existing[field] is None and value is not None:
                        existing[field] = value

        return [merged[k] for k in order]
