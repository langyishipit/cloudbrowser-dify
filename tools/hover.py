from dify_plugin import Tool

from tools.common import BrowserAction


class HoverTool(BrowserAction, Tool):
    tool_name = "browser_hover"
    parameters = ("target", "element")
