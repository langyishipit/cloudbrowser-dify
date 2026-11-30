from dify_plugin import Tool

from tools.common import BrowserAction


class NavigateTool(BrowserAction, Tool):
    tool_name = "browser_navigate"
    parameters = ("url",)
