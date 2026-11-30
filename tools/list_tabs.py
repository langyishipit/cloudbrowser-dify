from dify_plugin import Tool

from cloudbrowser_mcp import call_tool
from tools.common import browser_id, structured_result


class ListTabsTool(Tool):
    def _invoke(self, parameters):
        data = structured_result(call_tool(self.runtime.credentials.get("api_token"), "browser_list_tabs", {
            "browserId": browser_id(parameters.get("browser_id")),
        }))
        yield self.create_json_message(data)
        yield self.create_variable_message("tabs", data["tabs"])
