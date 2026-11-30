from dify_plugin import Tool

from tools.common import BrowserAction


class SelectOptionTool(BrowserAction, Tool):
    tool_name = "browser_select_option"
    parameters = ("target", "element", "values")
