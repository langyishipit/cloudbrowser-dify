from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from cloudbrowser_mcp import CloudbrowserError, call_tool


class CloudbrowserProvider(ToolProvider):
    def _validate_credentials(self, credentials):
        try:
            call_tool(credentials.get("api_token"), "list_browsers", {"limit": 1})
        except CloudbrowserError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
