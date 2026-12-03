import typing

from common.py.utils import debug_print
from ...base.component import ConnectorComponent


class DataverseConnectorComponent(ConnectorComponent):
    """
    The Dataverse connector component class.
    """

    def __init__(self):
        from ..execution import DataverseJobExecutor, DataverseRequestsHandler

        super().__init__(
            executor_type=DataverseJobExecutor,
            handler_type=DataverseRequestsHandler,
            module_name=__name__,
        )

    def _add_connector_settings(self) -> None:
        from ..settings import get_dataverse_settings

        super()._add_connector_settings()

        self.data.config.add_defaults(get_dataverse_settings())

    @staticmethod
    def instance() -> "DataverseConnectorComponent":
        """
        The global ``DataverseConnectorComponent`` instance.

        Raises:
            RuntimeError: If no instance has been created.
        """
        return typing.cast(DataverseConnectorComponent, ConnectorComponent.instance())
