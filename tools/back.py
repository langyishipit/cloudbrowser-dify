from dify_plugin import Tool

from tools.common import BrowserAction


class BackTool(BrowserAction, Tool):
    tool_name = "browser_navigate_back"
