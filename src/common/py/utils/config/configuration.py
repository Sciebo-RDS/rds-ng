import typing
import os

from .setting_id import SettingID


class Configuration:
    """
    Encapsulates configuration settings and their fallback default values.

    Settings can be loaded from a configuration file (in *TOML* format) or provided as environment variables (see below).

    All settings are accessed by an identifier of type ``SettingID``, which represents settings in a path-like format;
    ``General.Debug``, for example, refers to a setting called ``Debug`` in the ``General` section.

    A corresponding configuration file would look like this::

        [General]
        Debug = True

    A setting identifier is translated to its corresponding environment variable name by replacing all dots (.) with underscores (_),
    prepending a prefix (defaults to *'RDS'*), as well as making everything uppercase::

        General.Debug -> RDS_GENERAL_DEBUG

    Notes:
        When accessing a setting value, a default value must *always* be present. This means that before a setting can be accessed,
        a default value must be added using ``add_defaults``.
    """

    def __init__(self, *, env_prefix: str = "RDS"):
        """
        Args:
            env_prefix: The prefix to use when generating the environment variable name of a setting.
        """
        self._settings_file = ""

        self._settings = {}
        self._defaults = {}

        self._env_prefix = env_prefix

    def load(self, filename: str) -> None:
        """
        Loads settings from a *TOML* file.

        Args:
            filename: The file to load.

        Raises:
            FileNotFoundError: If the specified file doesn't exist or couldn't be opened.
        """
        self._settings_file = filename

        if os.path.exists(filename):
            with open(filename, "rb") as file:
                import tomllib

                self._settings = tomllib.load(file)
        else:
            raise FileNotFoundError("Configuration file doesn't exist")

    def add_defaults(self, defaults: typing.Dict[SettingID, typing.Any]) -> None:
        """
        Adds default values for settings, merging the new defaults into the existing ones.

        Args:
            defaults: A dictionary containing the new default values.

        Notes:
            It is always necessary to add a default value for a setting before accessing it.
        """
        from deepmerge import always_merger

        for key, value in defaults.items():
            values = {}
            self._unfold_dict_item(key.split(), values, value)
            self._defaults = always_merger.merge(self._defaults, values)

    def value(self, key: SettingID, *, pre_category: str | None = None) -> typing.Any:
        """
        Gets the value of a setting.

        The value is first looked up in the environment variables. If not found, the loaded settings are searched.
        If that also fails, the defaults are used.

        Args:
            key: The identifier of the setting.
            pre_category: An optional additional category prepended to the key; if the value isn't found there, the key itself is tried.

        Returns:
            The value of the setting.

        Raises:
            KeyError: The setting identifier was not found in the defaults.
        """
        default = self._traverse_dict(key.split(), self._defaults)
        return self._value(key, default, pre_category=pre_category)

    def value_with_default(
        self, key: SettingID, default: typing.Any, *, pre_category: str | None = None
    ) -> typing.Any:
        """
        Gets the value of a setting.

        The value is first looked up in the environment variables. If not found, the loaded settings are searched.

        Args:
            key: The identifier of the setting.
            default: The default fallback value.
            pre_category: An optional additional category prepended to the key; if the value isn't found there, the key itself is tried.

        Returns:
            The value of the setting.
        """
        return self._value(key, default, pre_category=pre_category)

    def _value(
        self, key: SettingID, default: typing.Any, *, pre_category: str | None = None
    ) -> typing.Any:
        def _get_value(setting_id: SettingID) -> typing.Any:
            try:
                from .. import get_env_value

                return get_env_value(
                    setting_id.env_name(self._env_prefix), type(default)
                )
            except:  # pylint: disable=bare-except
                return self._traverse_dict(setting_id.split(), self._settings)

        if (
            full_key := (
                SettingID(category=f"{pre_category}.{key.category}", name=key.name)
                if pre_category
                else None
            )
        ) is not None:
            try:
                return _get_value(full_key)
            except:  # pylint: disable=bare-except
                pass

        try:
            return _get_value(key)
        except:  # pylint: disable=bare-except
            return default

    def _traverse_dict(self, path: typing.List[str], dct: typing.Dict) -> typing.Any:
        dct = dct[path[0]]
        return dct if len(path) == 1 else self._traverse_dict(path[1:], dct)

    def _unfold_dict_item(
        self, path: typing.List[str], dct: typing.Dict, value: typing.Any
    ) -> None:
        if len(path) == 1:
            dct[path[0]] = value
        else:
            if not path[0] in dct:
                dct[path[0]] = {}

            dct = dct[path[0]]
            self._unfold_dict_item(path[1:], dct, value)

    @property
    def settings_file(self) -> str:
        """
        The name of the currently loaded settings file.
        """
        return self._settings_file

    @property
    def settings(self) -> typing.Dict[str, typing.Any]:
        """
        The complete settings dictionary.
        """
        return self._settings
