from dify_plugin import Tool

from tools.common import BrowserAction


class PressKeyTool(BrowserAction, Tool):
    tool_name = "browser_press_key"
    parameters = ("key",)
