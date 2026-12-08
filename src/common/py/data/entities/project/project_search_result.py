from dataclasses import dataclass

from dataclasses_json import dataclass_json

from ..metadata import MetadataObjects

from .project import ProjectID


@dataclass_json
@dataclass(kw_only=True)
class ProjectSearchResult:
    """
    A single result of a project search.

    This only contains data that is safe to expose to other users: in particular,
    the ``resources_path`` (the location of the actual data) is deliberately not
    included for foreign projects.

    Attributes:
        project_id: The unique project identifier.
        title: The title of the project.
        description: An optional project description.
        owner_name: The display name of the project owner.
        metadata: The project metadata objects.
        is_owner: Whether the project belongs to the user performing the search.
    """

    project_id: ProjectID
    title: str
    description: str
    owner_name: str
    metadata: MetadataObjects
    is_owner: bool
