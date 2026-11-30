from dify_plugin import Tool

from cloudbrowser_mcp import disconnect


class DisconnectTool(Tool):
    def _invoke(self, parameters):
        disconnect(self.runtime.credentials.get("api_token"), parameters.get("browser_session"))
        yield self.create_text_message("The Cloudbrowser tool session is disconnected.")
