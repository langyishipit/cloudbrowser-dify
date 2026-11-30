from dify_plugin import Tool

from tools.common import BrowserAction


class ClickTool(BrowserAction, Tool):
    tool_name = "browser_click"
    parameters = ("target", "element", "button", "doubleClick", "modifiers")
