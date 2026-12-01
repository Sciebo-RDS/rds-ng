import typing

from common.py.utils.config import Configuration, SettingID


def get_tenant_config_value(
    cfg: Configuration, key: SettingID, *, host_instance: str
) -> typing.Any:
    """
    Gets a configuration value that can be overridden for specific tenants.

    Args:
        cfg: The configuration.
        key: The settings key.
        host_instance: The host instance ID.

    Returns:
        The configuration value.
    """

    if host_instance == "":
        raise RuntimeError("Missing host instance for configuration value")

    return cfg.value(key, pre_category=f"tenant.{host_instance}")


def get_tenant_config_value_with_default(
    cfg: Configuration, key: SettingID, default: typing.Any, *, host_instance: str
) -> typing.Any:
    """
    Gets a configuration value with a fallback default that can be overridden for specific tenants.

    Args:
        cfg: The configuration.
        key: The settings key.
        default: The default fallback value.
        host_instance: The host instance ID.

    Returns:
        The configuration value.
    """

    if host_instance == "":
        raise RuntimeError("Missing host instance for configuration value")

    return cfg.value_with_default(key, default, pre_category=f"tenant.{host_instance}")
