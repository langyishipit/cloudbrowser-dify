from dify_plugin import Tool

from tools.common import BrowserAction


class DragTool(BrowserAction, Tool):
    tool_name = "browser_drag"
    parameters = ("startTarget", "endTarget", "startElement", "endElement")
