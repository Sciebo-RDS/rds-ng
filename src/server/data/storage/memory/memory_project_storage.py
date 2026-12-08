import threading
import typing

from common.py.data.entities.project import Project, ProjectID, ProjectSearchResult
from common.py.data.entities.user import HostID, UserID
from common.py.data.storage import ProjectStorage


class MemoryProjectStorage(ProjectStorage):
    """
    In-memory storage for projects.
    """

    _projects: typing.Dict[ProjectID, Project] = {}
    _lock = threading.RLock()

    def next_id(self) -> ProjectID:
        with MemoryProjectStorage._lock:
            ids = MemoryProjectStorage._projects.keys()
            if len(ids) > 0:
                return max(ids) + 1
            else:
                return 1000

    def add(self, entity: Project) -> None:
        with MemoryProjectStorage._lock:
            MemoryProjectStorage._projects[entity.project_id] = entity

    def remove(self, entity: Project) -> None:
        with MemoryProjectStorage._lock:
            try:
                del MemoryProjectStorage._projects[entity.project_id]
            except Exception as exc:  # pylint: disable=broad-exception-caught
                from common.py.data.storage import StorageException

                raise StorageException(
                    f"A project with ID {entity.project_id} was not found"
                ) from exc

    def get(self, key: ProjectID) -> Project | None:
        with MemoryProjectStorage._lock:
            return (
                MemoryProjectStorage._projects[key]
                if key in MemoryProjectStorage._projects
                else None
            )

    def list(self) -> typing.List[Project]:
        with MemoryProjectStorage._lock:
            return list(MemoryProjectStorage._projects.values())

    def filter_by_user(self, user_id: UserID) -> typing.List[Project]:
        with MemoryProjectStorage._lock:
            return list(
                filter(
                    lambda proj: proj.user_id == user_id,
                    MemoryProjectStorage._projects.values(),
                )
            )

    def search(
        self,
        query: str,
        *,
        host_id: HostID,
        user_id: UserID,
        limit: int = 50,
    ) -> typing.List[ProjectSearchResult]:
        if not query or not query.strip():
            return []

        term = query.strip().lower()

        results: typing.List[ProjectSearchResult] = []

        with MemoryProjectStorage._lock:
            for project in MemoryProjectStorage._projects.values():
                if project.status != Project.Status.ACTIVE:
                    continue

                if not (project.options.is_public or project.user_id == user_id):
                    continue

                if term not in project.title.lower() and term not in project.description.lower():
                    if not self._metadata_contains(project, term):
                        continue

                results.append(
                    ProjectSearchResult(
                        project_id=project.project_id,
                        title=project.title,
                        description=project.description,
                        owner_name=str(project.user_id),
                        metadata=(
                            project.features.project_metadata.metadata
                            if project.features is not None
                            and project.features.project_metadata is not None
                            else []
                        ),
                        is_owner=project.user_id == user_id,
                    )
                )

                if len(results) >= limit:
                    break

        return results

    def _metadata_contains(self, project: Project, term: str) -> bool:
        if project.features is None or project.features.project_metadata is None:
            return False

        for obj in project.features.project_metadata.metadata:
            if term in str(obj.value).lower():
                return True

        return False
