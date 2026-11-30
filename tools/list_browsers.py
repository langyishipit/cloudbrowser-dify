from dify_plugin import Tool

from cloudbrowser_mcp import INVALID_RESPONSE, CloudbrowserError, call_tool
from tools.common import browser_id, structured_result


class ListBrowsersTool(Tool):
    def _invoke(self, parameters):
        arguments = {"limit": parameters.get("limit") or 20}
        if cursor := parameters.get("cursor"):
            arguments["cursor"] = browser_id(cursor)
        data = structured_result(call_tool(self.runtime.credentials.get("api_token"), "list_browsers", arguments))
        browsers = data.get("browsers")
        if not isinstance(browsers, list):
            raise CloudbrowserError(INVALID_RESPONSE)
        yield self.create_json_message(data)
        yield self.create_variable_message("browsers", browsers)
        yield self.create_variable_message("next_cursor", data.get("nextCursor") or "")
