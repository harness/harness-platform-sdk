"""Unit tests for proxy and CA certificate support in HarnessClient."""

import os
import ssl
import tempfile
from unittest.mock import MagicMock, patch

import certifi
import pytest

from harness_platform_sdk import HarnessClient, HarnessConfig


@pytest.mark.unit
class TestProxyConfiguration:
    """Test proxy configuration via HarnessConfig."""

    def test_proxy_from_https_proxy_env(self, monkeypatch):
        """Test proxy URL read from HTTPS_PROXY environment variable."""
        monkeypatch.setenv("HTTPS_PROXY", "http://proxy.corp:8080")
        monkeypatch.delenv("HTTP_PROXY", raising=False)
        monkeypatch.delenv("https_proxy", raising=False)
        monkeypatch.delenv("http_proxy", raising=False)

        config = HarnessConfig(api_key="test", account_id="test")
        assert config.proxy == "http://proxy.corp:8080"

    def test_proxy_from_http_proxy_env(self, monkeypatch):
        """Test proxy URL read from HTTP_PROXY environment variable."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("https_proxy", raising=False)
        monkeypatch.setenv("HTTP_PROXY", "http://proxy.corp:3128")
        monkeypatch.delenv("http_proxy", raising=False)

        config = HarnessConfig(api_key="test", account_id="test")
        assert config.proxy == "http://proxy.corp:3128"

    def test_proxy_env_priority(self, monkeypatch):
        """Test proxy environment variable priority (HTTPS_PROXY > HTTP_PROXY)."""
        monkeypatch.setenv("HTTPS_PROXY", "http://https-proxy:8080")
        monkeypatch.setenv("HTTP_PROXY", "http://http-proxy:8080")
        monkeypatch.setenv("https_proxy", "http://https-proxy-lower:8080")
        monkeypatch.setenv("http_proxy", "http://http-proxy-lower:8080")

        config = HarnessConfig(api_key="test", account_id="test")
        # HTTPS_PROXY takes priority
        assert config.proxy == "http://https-proxy:8080"

    def test_proxy_explicit_overrides_env(self, monkeypatch):
        """Test explicit proxy parameter overrides environment variables."""
        monkeypatch.setenv("HTTPS_PROXY", "http://proxy-from-env:8080")

        config = HarnessConfig(
            api_key="test", account_id="test", proxy="http://explicit-proxy:9090"
        )
        assert config.proxy == "http://explicit-proxy:9090"

    def test_proxy_empty_string_disables_env(self, monkeypatch):
        """Test proxy empty string disables environment variable lookup."""
        monkeypatch.setenv("HTTPS_PROXY", "http://proxy-from-env:8080")

        config = HarnessConfig(api_key="test", account_id="test", proxy="")
        # Empty string is falsy but explicitly set, so env should not be used
        assert config.proxy == ""

    def test_proxy_with_credentials(self, monkeypatch):
        """Test proxy URL with embedded credentials."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        proxy_url = "http://user:pass@proxy.corp:8080"
        config = HarnessConfig(api_key="test", account_id="test", proxy=proxy_url)
        assert config.proxy == proxy_url

    def test_config_repr_redacts_proxy_credentials(self, monkeypatch):
        """Test __repr__ redacts proxy credentials."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        config = HarnessConfig(
            api_key="test", account_id="test", proxy="http://user:pass@proxy.corp:8080/path"
        )
        repr_str = repr(config)
        assert "proxy='http://***@proxy.corp:8080/path'" in repr_str
        assert "user" not in repr_str
        assert "pass" not in repr_str

    def test_config_repr_no_credentials_in_proxy(self, monkeypatch):
        """Test __repr__ with proxy URL without credentials."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        config = HarnessConfig(api_key="test", account_id="test", proxy="http://proxy.corp:8080")
        repr_str = repr(config)
        assert "proxy='http://proxy.corp:8080'" in repr_str


@pytest.mark.unit
class TestCACertConfiguration:
    """Test CA certificate configuration via HarnessConfig."""

    def test_ca_cert_from_requests_ca_bundle_env(self, monkeypatch):
        """Test CA cert path read from REQUESTS_CA_BUNDLE environment variable."""
        cert_path = "/etc/ssl/certs/ca-bundle.crt"
        monkeypatch.setenv("REQUESTS_CA_BUNDLE", cert_path)

        config = HarnessConfig(api_key="test", account_id="test")
        assert config.ca_cert == cert_path

    def test_ca_cert_explicit_overrides_env(self, monkeypatch):
        """Test explicit ca_cert parameter overrides environment variables."""
        monkeypatch.setenv("REQUESTS_CA_BUNDLE", "/etc/ssl/certs/ca-bundle.crt")

        explicit_cert_path = "/path/to/custom/ca.crt"
        config = HarnessConfig(api_key="test", account_id="test", ca_cert=explicit_cert_path)
        assert config.ca_cert == explicit_cert_path

    def test_cert_file_and_key_file_fields(self):
        """Test cert_file and key_file configuration fields."""
        config = HarnessConfig(
            api_key="test",
            account_id="test",
            cert_file="/path/to/client.crt",
            key_file="/path/to/client.key",
        )
        assert config.cert_file == "/path/to/client.crt"
        assert config.key_file == "/path/to/client.key"


@pytest.mark.unit
class TestSSLContextBuilding:
    """Test SSL context building in HarnessClient."""

    def test_build_ssl_context_uses_certifi_by_default(self):
        """Test SSL context uses certifi by default."""
        client = HarnessClient(api_key="test", account_id="test")
        ctx = client._build_ssl_context()

        assert isinstance(ctx, ssl.SSLContext)
        assert ctx.verify_mode == ssl.CERT_REQUIRED

    def test_build_ssl_context_with_verify_ssl_false(self, monkeypatch):
        """Test SSL context with verify_ssl=False sets CERT_NONE."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(api_key="test", account_id="test", verify_ssl=False)
            client = HarnessClient(config=config)
            ctx = client._build_ssl_context()

            assert ctx.verify_mode == ssl.CERT_NONE
            assert ctx.check_hostname is False

    def test_build_ssl_context_with_custom_ca_cert(self):
        """Test SSL context with custom CA certificate file."""
        # Use certifi's actual CA bundle as a valid test cert
        ca_path = certifi.where()

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(api_key="test", account_id="test", ca_cert=ca_path)
            client = HarnessClient(config=config)
            ctx = client._build_ssl_context()

            assert isinstance(ctx, ssl.SSLContext)
            # Verify the context is configured with the custom CA
            assert ctx.verify_mode == ssl.CERT_REQUIRED

    def test_build_ssl_context_ca_cert_not_found_raises(self):
        """Test SSL context raises FileNotFoundError for missing CA cert."""
        config = HarnessConfig(
            api_key="test", account_id="test", ca_cert="/nonexistent/ca-cert.crt"
        )
        # Error is raised during client initialization via _build_http_client
        with pytest.raises(FileNotFoundError, match="CA certificate file not found"):
            HarnessClient(config=config)

    def test_build_ssl_context_client_cert_not_found_raises(self):
        """Test SSL context raises FileNotFoundError for missing client cert."""
        config = HarnessConfig(
            api_key="test", account_id="test", cert_file="/nonexistent/client.crt"
        )
        # Error is raised during client initialization via _build_http_client
        with pytest.raises(FileNotFoundError, match="Client certificate file not found"):
            HarnessClient(config=config)

    def test_build_ssl_context_x509_strict_flag_patch(self, monkeypatch):
        """Test SSL_VERIFY_X509_STRICT=false clears X509 verification flags."""
        monkeypatch.setenv("SSL_VERIFY_X509_STRICT", "false")

        client = HarnessClient(api_key="test", account_id="test")
        ctx = client._build_ssl_context()

        # Verify flags should have X509_STRICT cleared
        assert not (ctx.verify_flags & ssl.VERIFY_X509_STRICT)


@pytest.mark.unit
class TestProxyResolution:
    """Test proxy resolution logic in HarnessClient."""

    def test_resolve_proxy_returns_none_when_no_proxy_set(self):
        """Test _resolve_proxy returns None when proxy not configured."""
        config = HarnessConfig(api_key="test", account_id="test", proxy=None)
        client = HarnessClient(config=config)
        proxy = client._resolve_proxy()

        assert proxy is None

    def test_resolve_proxy_returns_proxy_when_set(self):
        """Test _resolve_proxy returns proxy URL when configured."""
        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(
                api_key="test", account_id="test", proxy="http://proxy.corp:8080"
            )
            client = HarnessClient(config=config)
            proxy = client._resolve_proxy()

            assert proxy == "http://proxy.corp:8080"

    @patch("harness_platform_sdk.client.proxy_bypass_environment")
    def test_resolve_proxy_respects_no_proxy(self, mock_bypass):
        """Test _resolve_proxy respects NO_PROXY environment variable."""
        mock_bypass.return_value = True

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(
                api_key="test", account_id="test", proxy="http://proxy.corp:8080"
            )
            client = HarnessClient(config=config)
            proxy = client._resolve_proxy()

            assert proxy is None
            # Called at least once (may be called more if _build_http_client also calls it)
            assert mock_bypass.call_count >= 1
            mock_bypass.assert_called_with("app.harness.io")

    @patch("harness_platform_sdk.client.proxy_bypass_environment")
    def test_resolve_proxy_uses_proxy_when_not_in_no_proxy(self, mock_bypass):
        """Test _resolve_proxy uses proxy when host not in NO_PROXY."""
        mock_bypass.return_value = False

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(
                api_key="test", account_id="test", proxy="http://proxy.corp:8080"
            )
            client = HarnessClient(config=config)
            proxy = client._resolve_proxy()

            assert proxy == "http://proxy.corp:8080"


@pytest.mark.unit
class TestHTTPClientBuilding:
    """Test HTTP client building with proxy and SSL settings."""

    @patch("harness_platform_sdk.client.httpx.HTTPTransport")
    def test_build_http_client_without_proxy(self, mock_transport_class):
        """Test HTTP client building without proxy."""
        mock_transport = MagicMock()
        mock_transport_class.return_value = mock_transport

        client = HarnessClient(api_key="test", account_id="test")

        # Verify transport was created with SSL context but no proxy
        mock_transport_class.assert_called()
        call_kwargs = mock_transport_class.call_args[1]
        assert "verify" in call_kwargs
        assert call_kwargs.get("proxy") is None

    @patch("harness_platform_sdk.client.httpx.Proxy")
    @patch("harness_platform_sdk.client.httpx.HTTPTransport")
    def test_build_http_client_with_proxy(self, mock_transport_class, mock_proxy_class):
        """Test HTTP client building with proxy."""
        mock_transport = MagicMock()
        mock_transport_class.return_value = mock_transport
        mock_proxy = MagicMock()
        mock_proxy_class.return_value = mock_proxy

        config = HarnessConfig(api_key="test", account_id="test", proxy="http://proxy.corp:8080")
        client = HarnessClient(config=config)

        # Verify proxy was passed to transport
        mock_proxy_class.assert_called()
        call_kwargs = mock_transport_class.call_args[1]
        assert call_kwargs.get("proxy") == mock_proxy


@pytest.mark.unit
class TestClientProxyKwarg:
    """Test proxy kwarg in HarnessClient constructor."""

    def test_client_proxy_kwarg_overrides_config(self, monkeypatch):
        """Test proxy kwarg in constructor overrides config."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            config = HarnessConfig(
                api_key="test", account_id="test", proxy="http://config-proxy:8080"
            )
            client = HarnessClient(config=config, proxy="http://kwarg-proxy:9090")

            assert client._config.proxy == "http://kwarg-proxy:9090"

    def test_client_proxy_kwarg_with_api_key_args(self, monkeypatch):
        """Test proxy kwarg with api_key/account_id keyword arguments."""
        monkeypatch.delenv("HTTPS_PROXY", raising=False)
        monkeypatch.delenv("HTTP_PROXY", raising=False)

        with patch("harness_platform_sdk.client.httpx.HTTPTransport"):
            client = HarnessClient(
                api_key="test", account_id="test", proxy="http://kwarg-proxy:8080"
            )

            assert client._config.proxy == "http://kwarg-proxy:8080"


@pytest.mark.unit
class TestSSLContextReuseForProxy:
    """Test that SSL context is reused for both connection and proxy."""

    @patch("harness_platform_sdk.client.httpx.Proxy")
    @patch("harness_platform_sdk.client.httpx.HTTPTransport")
    def test_ssl_context_reused_for_https_proxy(self, mock_transport_class, mock_proxy_class):
        """Test SSL context is passed to httpx.Proxy for HTTPS proxies."""
        mock_transport = MagicMock()
        mock_transport_class.return_value = mock_transport
        mock_proxy = MagicMock()
        mock_proxy_class.return_value = mock_proxy

        config = HarnessConfig(api_key="test", account_id="test", proxy="https://proxy.corp:8443")
        client = HarnessClient(config=config)

        # Verify proxy was created with ssl_context
        mock_proxy_class.assert_called()
        call_args = mock_proxy_class.call_args
        assert call_args[0][0] == "https://proxy.corp:8443"
        assert "ssl_context" in call_args[1]
