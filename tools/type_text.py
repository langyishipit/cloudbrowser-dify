from dify_plugin import Tool

from tools.common import BrowserAction


class TypeTextTool(BrowserAction, Tool):
    tool_name = "browser_type"
    parameters = ("target", "element", "submit", "slowly")

    def arguments(self, parameters):
        return {**super().arguments(parameters), "text": parameters["text"]}
