import json
import pathlib
import re
import typing
from pathlib import PosixPath

from ..properties import ProfileID, PropertyProfile
from .metadata_profile_container import (
    MetadataProfileContainer,
    MetadataProfileContainerList,
)


def filter_containers(
    containers: MetadataProfileContainerList,
    *,
    category: str | None = None,
    roles: typing.List[MetadataProfileContainer.Role] | None = None,
    owner: str | None = None,
    enabled_profiles: typing.List[ProfileID] | None = None,
) -> MetadataProfileContainerList:
    """
    Gets all containers from a list matching the specified category and role.

    Args:
        containers: The list of containers.
        category: The category to match; if None, all profiles will match.
        roles: The roles to match; if None, all profiles will match.
        owner: An optional owner of the profile.
        enabled_profiles: A list of user-enabled optional profiles; if None, all profiles will match.

    Returns:
        List of all matching containers.
    """

    def _is_container_selected(cntnr: MetadataProfileContainer) -> bool:
        if (
            cntnr.role == MetadataProfileContainer.Role.DEFAULT
            or enabled_profiles is None
        ):
            return True
        elif cntnr.role == MetadataProfileContainer.Role.OPTIONAL:
            for profile_id in enabled_profiles:
                if (
                    profile_id[0] == cntnr.profile.metadata.id[0]
                    and profile_id[1] == cntnr.profile.metadata.id[1]
                ):
                    return True

        return False

    filtered_containers: MetadataProfileContainerList = []
    for container in containers:
        if (category is None or container.category == category) and (
            roles is None or container.role in roles
        ):
            if _is_container_selected(container):
                if container.owner is None or (
                    owner is not None and owner.casefold() == container.owner.casefold()
                ):
                    filtered_containers.append(container)
    return filtered_containers


def containers_from_folder(
    folder: pathlib.PosixPath, *, default_category: str | None = None
) -> MetadataProfileContainerList:
    """
    Loads all profiles from the specified folder. The files are separated into distinct folders that
    represent the various profile categories. Within each category folder, subfolders represent the
    profile roles, and each role folder can hold an arbitrary number of profiles. Furthermore,
    ownership can be applied by appending the owner's ID with a . to the filename (e.g., metadata.owner.json).

    Args:
        folder: The folder to load.
        default_category: A default category for all profiles, skipping category directory parsing.

    Returns:
        A list of all loaded profiles.
    """

    containers: MetadataProfileContainerList = []

    def _extract_owner(profile_file: PosixPath) -> str | None:
        try:
            matches = re.match(r".*\.(.*).json", profile_file.name, re.IGNORECASE)
            owner = matches.group(1)
            return owner
        except:  # pylint: disable=bare-except
            return None

    def _read_role_folder(category: str, path: PosixPath) -> None:
        for role_item in path.iterdir():
            if role_item.is_dir():
                role = role_item.name

                if role not in MetadataProfileContainer.Role:
                    return

                # All .json files are loaded as profiles
                for profile_file in role_item.iterdir():
                    profile_file = typing.cast(PosixPath, profile_file)

                    if (
                        profile_file.is_file()
                        and profile_file.suffix.lower() == ".json"
                    ):
                        try:
                            with open(profile_file, "r") as file:
                                profile = PropertyProfile.from_dict(json.load(file))
                                containers.append(
                                    MetadataProfileContainer(
                                        category=category,
                                        role=typing.cast(
                                            MetadataProfileContainer.Role, role
                                        ),
                                        owner=_extract_owner(profile_file),
                                        profile=profile,
                                    )
                                )
                        except:  # pylint: disable=bare-except
                            pass

    if default_category is not None:
        _read_role_folder(default_category, folder)
    else:
        # All subfolders in the given folder are treated as categories
        for category_item in folder.iterdir():
            category_item = typing.cast(pathlib.PosixPath, category_item)
            if category_item.is_dir():
                _read_role_folder(category_item.name, category_item)

    return containers
