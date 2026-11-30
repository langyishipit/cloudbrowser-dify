from dify_plugin import Tool

from tools.common import BrowserAction


class WaitForTool(BrowserAction, Tool):
    tool_name = "browser_wait_for"
    parameters = ("time", "text", "textGone")
