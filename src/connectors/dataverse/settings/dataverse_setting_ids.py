from common.py.utils.config import SettingID


class DataverseSettingIDs:
    # pylint: disable=too-few-public-methods
    """
    Identifiers for Dataverse settings.

    Attributes:
        COLLECTION_ID: The default collection identifier; leave empty to use the username (value type: ``string``).
    """
    COLLECTION_ID = SettingID("dataverse", "collection_id")
