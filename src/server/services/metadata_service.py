from common.py.api import GetMetadataProfilesCommand, GetMetadataProfilesReply
from common.py.data.entities.metadata import filter_containers
from common.py.services import Service

from .server_service_context import ServerServiceContext
from ..component import ServerComponent


def create_metadata_service(comp: ServerComponent) -> Service:
    """
    Creates the session service that handles all metadata/profiles messages.

    Args:
        comp: The main component instance.

    Returns:
        The newly created service.
    """

    svc = comp.create_service("Metadata service", context_type=ServerServiceContext)

    @svc.message_handler(GetMetadataProfilesCommand, is_async=True)
    def get_metadata_profiles(
        msg: GetMetadataProfilesCommand, ctx: ServerServiceContext
    ) -> None:
        containers = comp.server_data.profile_containers
        if ctx.user is not None:
            containers = filter_containers(
                containers,
                owner=ctx.user.host_id,
            )

        GetMetadataProfilesReply.build(
            ctx.message_builder, msg, profiles=containers
        ).emit()

    return svc
