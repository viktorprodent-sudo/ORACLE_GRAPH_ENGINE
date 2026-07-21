from core.interfaces import Stage

from export.content_exporter import export_content
from export.editor_exporter import export_editor


class ContentStage(Stage):

    def execute(self, pipeline):

        export_content(pipeline.graph)

        export_editor(pipeline.graph)

        print("[Content] feuilles Excel générées.")

        return pipeline