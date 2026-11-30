from dify_plugin import Tool

from tools.common import BrowserAction


class FillFormTool(BrowserAction, Tool):
    tool_name = "browser_fill_form"
    parameters = ("fields",)
