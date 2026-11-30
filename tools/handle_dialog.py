from dify_plugin import Tool

from tools.common import BrowserAction


class HandleDialogTool(BrowserAction, Tool):
    tool_name = "browser_handle_dialog"
    parameters = ("accept",)

    def arguments(self, parameters):
        arguments = super().arguments(parameters)
        if arguments.get("accept") in ("true", "false"):
            arguments["accept"] = arguments["accept"] == "true"
        if parameters.get("promptText") is not None:
            arguments["promptText"] = parameters["promptText"]
        return arguments
