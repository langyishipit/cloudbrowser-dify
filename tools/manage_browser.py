from dify_plugin import Tool

from cloudbrowser_mcp import call_tool
from tools.common import browser_id, structured_result


class ManageBrowserTool(Tool):
    def _invoke(self, parameters):
        arguments = {
            "browserId": browser_id(parameters.get("browser_id")),
            "action": parameters["action"],
            "requestId": parameters["requestId"],
        }
        if arguments["action"] == "fork":
            if name := parameters.get("name"):
                arguments["name"] = name
            start_paused = parameters.get("startPaused")
            if start_paused in ("true", "false"):
                arguments["startPaused"] = start_paused == "true"

        data = structured_result(call_tool(self.runtime.credentials.get("api_token"), "cloudbrowser_manage_browser", arguments))
        yield self.create_json_message(data)
        yield self.create_variable_message("operation_id", data["operationId"])
        yield self.create_variable_message("browser_id", data["browserId"])
        yield self.create_variable_message("status", data["status"])
        yield self.create_variable_message("live_view_url", data["liveViewUrl"])
