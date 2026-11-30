from dify_plugin import Tool

from cloudbrowser_mcp import call_tool
from tools.common import browser_id, structured_result


class InspectTabTool(Tool):
    def _invoke(self, parameters):
        data = structured_result(call_tool(self.runtime.credentials.get("api_token"), "browser_inspect", {
            "browserId": browser_id(parameters.get("browser_id")),
            "tabId": parameters["tabId"],
        }))
        yield self.create_json_message(data)
        yield self.create_text_message(data["text"])
        yield self.create_variable_message("title", data["title"])
        yield self.create_variable_message("heading", data["heading"])
