import threading
import typing

from sqlalchemy import String, Table, and_, cast, or_, select
from sqlalchemy.orm import Session, selectinload

from common.py.data.entities.project import Project, ProjectID, ProjectSearchResult
from common.py.data.entities.project.features import ProjectMetadataFeature
from common.py.data.entities.user import HostID, User, UserID
from common.py.data.storage import ProjectStorage

from .database_storage_accessor import DatabaseStorageAccessor


class DatabaseProjectStorage(ProjectStorage):
    """
    Database storage for projects.
    """

    _lock = threading.RLock()

    def __init__(self, session: Session, table: Table):
        super().__init__()

        self._session = session
        self._table = table

        self._accessor = DatabaseStorageAccessor[Project, ProjectID](
            Project, self._session, self._lock
        )

    def next_id(self) -> ProjectID:
        from sqlalchemy import func

        statement = select(func.max(self._table.c.project_id))
        if (proj_id := self._session.execute(statement).scalar_one()) is not None:
            return typing.cast(ProjectID, proj_id + 1)

        return 1

    def add(self, entity: Project) -> None:
        self._accessor.add(entity)

    def remove(self, entity: Project) -> None:
        self._accessor.remove(entity)

    def get(self, key: ProjectID) -> Project | None:
        return self._accessor.get(key)

    def list(self) -> typing.List[Project]:
        return self._accessor.list()

    def filter_by_user(self, user_id: UserID) -> typing.List[Project]:
        return self._accessor.filter(self._table.c.user_id == user_id)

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

        pattern = f"%{query.strip()}%"

        statement = (
            select(Project, User.name)
            .join(User, Project.user_id == User.user_id)
            .outerjoin(
                ProjectMetadataFeature,
                ProjectMetadataFeature.project_id == Project.project_id,
            )
            .options(
                selectinload(Project.features).selectinload(
                    Project.Features.project_metadata
                )
            )
            .where(
                Project.status == Project.Status.ACTIVE.value,
                or_(
                    # Public projects of the current host
                    and_(
                        self._table.c.opt__is_public == True,  # noqa: E712
                        User.host_id == host_id,
                    ),
                    # The current user's own projects are always visible
                    Project.user_id == user_id,
                ),
                or_(
                    Project.title.ilike(pattern),
                    Project.description.ilike(pattern),
                    cast(ProjectMetadataFeature.metadata, String).ilike(pattern),
                ),
            )
            .limit(limit)
        )

        rows = self._session.execute(statement).all()

        results: typing.List[ProjectSearchResult] = []

        for project, owner_name in rows:
            metadata = []
            if project.features is not None:
                if project.features.project_metadata is not None:
                    metadata = project.features.project_metadata.metadata

            results.append(
                ProjectSearchResult(
                    project_id=project.project_id,
                    title=project.title,
                    description=project.description,
                    owner_name=owner_name,
                    metadata=metadata,
                    is_owner=project.user_id == user_id,
                )
            )

        return results
