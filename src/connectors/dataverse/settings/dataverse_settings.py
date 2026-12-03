import typing

from common.py.utils.config import SettingID


def get_dataverse_settings() -> typing.Dict[SettingID, typing.Any]:
    # pylint: disable=too-few-public-methods
    """
    Gets default values for all Dataverse settings.

    Returns:
        A dictionary mapping the setting identifiers to their default values.
    """

    from .dataverse_setting_ids import DataverseSettingIDs

    return {
        # Dataverse settings
        DataverseSettingIDs.COLLECTION_ID: "",
    }
