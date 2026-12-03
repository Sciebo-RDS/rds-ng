from ..utils.config import SettingID


class NetworkSettingIDs:
    # pylint: disable=too-few-public-methods
    """
    Identifiers for general networking settings.

    Attributes:
        API_KEY: An arbitrary API key to access protected resources (value type: ``string``).
        VERIFY_SSL: If enabled, SSL certificates will be verified (value type: ``bool``).
        TRANSMISSION_CHUNK_SIZE: The size (in bytes) for network transmissions (value type: ``int``).
        REGULAR_COMMAND_TIMEOUT: The timeout (in seconds) for commands (value type: ``float``).
        EXTERNAL_REQUESTS_TIMEOUT: The maximum time (in seconds) for requests to external services; set to 0 to disable (value type: ``float``).
    """
    API_KEY = SettingID("network", "api_key")

    VERIFY_SSL = SettingID("network", "verify_ssl")

    TRANSMISSION_CHUNK_SIZE = SettingID("network", "transmission_chunnk_size")

    REGULAR_COMMAND_TIMEOUT = SettingID("network", "regular_command_timeout")
    EXTERNAL_REQUESTS_TIMEOUT = SettingID("network", "external_requests_timeout")


class NetworkServerSettingIDs:
    # pylint: disable=too-few-public-methods
    """
    Identifiers for server-specific networking settings.

    Attributes:
        ALLOWED_ORIGINS: A comma-separated list of allowed origins; use the asterisk (*) to allow all (value type: ``string``).
        IDLE_TIMEOUT: The time (in seconds) until idle clients will be disconnected automatically; set to 0 to disable (value type: ``float``).
        CONNECTION_TIMEOUT: The maximum time (in seconds) for connection ping attempts (value type: ``float``).
    """
    ALLOWED_ORIGINS = SettingID("network.server", "allowed_origins")
    IDLE_TIMEOUT = SettingID("network.server", "idle_timeout")
    CONNECTION_TIMEOUT = SettingID("network.server", "connection_timeout")


class NetworkClientSettingIDs:
    # pylint: disable=too-few-public-methods
    """
    Identifiers for client-specific networking settings.

    Attributes:
        SERVER_ADDRESS: The address of the server the client should automatically connect to (value type: ``string``).
        CONNECTION_TIMEOUT: The maximum time (in seconds) for connection attempts (value type: ``float``).
    """
    SERVER_ADDRESS = SettingID("network.client", "server_address")
    CONNECTION_TIMEOUT = SettingID("network.client", "connection_timeout")
