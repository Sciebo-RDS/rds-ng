import copy
import time

from common.py.core.logging import debug, info, warning
from common.py.data.entities.connector import Connector
from common.py.data.entities.metadata import filter_containers
from common.py.data.verifiers.connector import ConnectorVerifier
from common.py.services import Service
from common.py.utils import EntryGuard

from ..component import ServerComponent

_MAX_CONNECTOR_AGE = (
    2.5 * 3600
)  # If no connector announce has been received within the last 2.5 hours, it will be purged


def create_connectors_service(comp: ServerComponent) -> Service:
    """
    Creates the connectors service.

    Args:
        comp: The main component instance.

    Returns:
        The newly created service.
    """

    from common.py.api.component import ComponentProcessEvent
    from common.py.api.connector import (
        ConnectorAnnounceEvent,
        ListConnectorsCommand,
        ListConnectorsReply,
    )

    from .server_service_context import ServerServiceContext

    svc = comp.create_service("Connectors service", context_type=ServerServiceContext)

    @svc.message_handler(ConnectorAnnounceEvent, is_async=True)
    def connector_announce(
        msg: ConnectorAnnounceEvent, ctx: ServerServiceContext
    ) -> None:
        info(
            "Connector announce received",
            scope="connectors",
            id=msg.connector_id,
            name=msg.display_name,
        )

        # Authorization data is stored in the context
        ctx.public_auth_settings.store_settings(
            msg.connector_id, msg.authorization_public
        )
        ctx.private_auth_settings.store_settings(
            msg.connector_id, msg.authorization_private
        )

        connector = Connector(
            connector_id=msg.connector_id,
            connector_address=msg.origin,
            name=msg.display_name,
            description=msg.description,
            category=msg.category,
            authorization=msg.authorization_public,
            options=msg.options,
            logos=msg.logos,
            metadata_profiles=msg.metadata_profiles,
            announce_timestamp=time.time(),
        )

        try:
            if (
                ex_connector := ctx.storage_pool.connector_storage.get(msg.connector_id)
            ) is not None:
                from common.py.data.entities.connector import apply_connector_update

                ConnectorVerifier(connector).verify_update()

                apply_connector_update(ex_connector, connector)
                debug(
                    "Connector updated",
                    scope="connectors",
                    id=msg.connector_id,
                    name=msg.display_name,
                )
            else:
                ConnectorVerifier(connector).verify_create()

                ctx.storage_pool.connector_storage.add(connector)
                debug(
                    "Connector added",
                    scope="connectors",
                    id=msg.connector_id,
                    name=msg.display_name,
                )
        except Exception as exc:  # pylint: disable=broad-exception-caught
            warning(
                "An invalid connector announce has been received",
                scope="connectors",
                id=msg.connector_id,
                name=msg.display_name,
                error=str(exc),
            )

    @svc.message_handler(ComponentProcessEvent, is_async=True)
    def purge_obsolete_connectors(
        msg: ComponentProcessEvent, ctx: ServerServiceContext
    ) -> None:
        with EntryGuard("purge_obsolete_connectors") as guard:
            if not guard.can_execute:
                return

            connectors = ctx.storage_pool.connector_storage.list()

            for connector in connectors:
                if msg.timestamp - connector.announce_timestamp >= _MAX_CONNECTOR_AGE:
                    ctx.storage_pool.connector_storage.remove(connector)
                    warning(
                        "Connector removed due to obsolescence",
                        scope="connectors",
                        id=connector.connector_id,
                        name=connector.name,
                    )

    @svc.message_handler(ListConnectorsCommand, is_async=True)
    def list_connectors(msg: ListConnectorsCommand, ctx: ServerServiceContext) -> None:
        connectors = ctx.storage_pool.connector_storage.list()

        if ctx.user is not None:
            from ..tenants import exclude_connector_for_tenant

            if (tenant := comp.tenants.get_tenant(ctx.user.host_id)) is not None:
                connectors = [
                    connector
                    for connector in connectors
                    if not exclude_connector_for_tenant(tenant, connector.connector_id)
                ]

            # We need to filter out profiles and thus modify the connectors here, so create a deep copy first
            connectors = copy.deepcopy(connectors)
            for connector in connectors:
                connector.metadata_profiles = filter_containers(
                    connector.metadata_profiles, owner=ctx.user.host_id
                )

        ListConnectorsReply.build(
            ctx.message_builder,
            msg,
            connectors=connectors,
        ).emit()

    return svc
