from dify_plugin import Tool

from tools.common import BrowserAction


class TabsTool(BrowserAction, Tool):
    tool_name = "browser_tabs"
    parameters = ("action", "index", "url")
