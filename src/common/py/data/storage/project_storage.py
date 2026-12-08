import abc
import typing

from .storage import Storage
from ..entities.project import Project, ProjectID, ProjectSearchResult
from ..entities.user import HostID, UserID


class ProjectStorage(Storage[Project, ProjectID], abc.ABC):
    """
    Storage for projects.
    """

    @abc.abstractmethod
    def filter_by_user(self, user_id: UserID) -> typing.List[Project]:
        """
        Returns projects associated with the specified user.

        Args:
            user_id: The user ID.

        Returns:
            The matching projects list.
        """

    @abc.abstractmethod
    def search(
        self,
        query: str,
        *,
        host_id: HostID,
        user_id: UserID,
        limit: int = 50,
    ) -> typing.List[ProjectSearchResult]:
        """
        Searches for projects across all users of the specified host.

        Only projects that are publicly visible (i.e., have the ``is_public``
        option set) are returned, along with all projects owned by ``user_id``.

        Args:
            query: The search query string.
            host_id: The host (Nextcloud instance) ID to scope the search to.
            user_id: The ID of the user performing the search.
            limit: The maximum number of results to return.

        Returns:
            The matching search results.
        """
