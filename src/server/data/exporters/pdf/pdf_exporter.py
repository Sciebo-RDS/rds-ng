from common.py.data.entities.metadata import (
    filter_containers,
    MetadataProfileContainer,
)
from common.py.data.entities.project import Project
from common.py.data.entities.project.features import (
    DataManagementPlanFeature,
    ProjectFeatureID,
)
from common.py.data.entities.user import HostID

from common.py.data.exporters import (
    ProjectExporter,
    ProjectExporterException,
    ProjectExporterID,
    ProjectExporterResult,
)
from server.data.exporters import ExporterTemplateProfileData


class PDFExporter(ProjectExporter):
    """
    PDF project exporter.
    """

    ExporterID: ProjectExporterID = "pdf"

    def __init__(
        self,
    ):
        super().__init__(
            PDFExporter.ExporterID,
            name="PDF",
            description="Exports to a PDF file",
            extension="pdf",
            scope=[DataManagementPlanFeature.feature_id],
        )

    def export(
        self,
        project: Project,
        scope: ProjectFeatureID | None = None,
        *,
        host_id: HostID | None = None,
    ) -> ProjectExporterResult:
        if scope == DataManagementPlanFeature.feature_id:
            return self._export_dmp(project, host_id=host_id)

        raise ProjectExporterException(f"Unsupported scope {scope}")

    def _export_dmp(
        self, project: Project, host_id: HostID | None
    ) -> ProjectExporterResult:
        # TODO: Use an external file
        template_header = """= #str("${project.title}") - Data Management Plan\n\n"""
        template_body = """% for key, value in dmp_metadata.items():
== #str("${value.label}")
% for item_value in value.values:
*#str("${item_value.label}")*

% for value_line in item_value.values:
#str("${value_line}")

% endfor

% endfor
% endfor

"""

        from .. import render_exporter_template
        from ....utils import typst_compile
        from ....component import ServerComponent

        containers = filter_containers(
            ServerComponent.instance().server_data.profile_containers,
            category=DataManagementPlanFeature.feature_id,
            enabled_profiles=project.features.dmp.enabled_metadata_profiles,
            owner=host_id,
        )

        output = render_exporter_template(project, template_header)
        for container in containers:
            output += render_exporter_template(
                project,
                template_body,
                profile_data={
                    "dmp_metadata": ExporterTemplateProfileData(
                        profile=container.profile,
                        metadata=project.features.dmp.plan,
                    )
                },
            )
        pdf_data = typst_compile(output)
        return ProjectExporterResult(mimetype="text/plain", data=pdf_data)
