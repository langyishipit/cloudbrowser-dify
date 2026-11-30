from urllib.parse import urljoin

from dify_plugin import Tool

import cloudbrowser_mcp
from cloudbrowser_mcp import INVALID_RESPONSE, CloudbrowserError, call_tool, selection_token
from tools.common import browser_id, structured_result


class SelectBrowserTool(Tool):
    def _invoke(self, parameters):
        selected_id = browser_id(parameters.get("browser_id"))
        data = structured_result(call_tool(self.runtime.credentials.get("api_token"), "cloudbrowser_select_browser", {
            "browserId": selected_id,
        }))
        live_view_url = urljoin(cloudbrowser_mcp.MCP_URL, f"/browsers/{selected_id}")
        if data.get("browserId") != selected_id or data.get("liveViewUrl") != live_view_url:
            raise CloudbrowserError(INVALID_RESPONSE)
        session = selection_token(data.get("cloudbrowserSession"))
        yield self.create_variable_message("browser_session", session)
        yield self.create_variable_message("live_view_url", live_view_url)
        yield self.create_text_message(f"Chrome is selected. Open it in Live View at {live_view_url}")
        if parameters.get("include_agent_session") is True:
            yield self.create_json_message({"browser_session": session, "live_view_url": live_view_url})
