from typing import Any

import httpx

MCP_URL = "https://cloudbrowser.tv/mcp"
TIMEOUT = httpx.Timeout(40.0, connect=10.0)
SELECTION_EXPIRED = "The Cloudbrowser session ended. Select the browser again and take a fresh snapshot."
UNAVAILABLE = "Cloudbrowser MCP is unreachable. Check the connection and try again."
INVALID_RESPONSE = "Cloudbrowser MCP returned an unexpected response."

ERROR_MESSAGES = {
    "invalid_token": "Use an active Cloudbrowser API token from Console → API Tokens.",
    "insufficient_scope": "Check the tool's scope. Listing needs browsers:read, browser actions need browsers:operate, and lifecycle actions need browsers:manage.",
    "browser_not_running": "Open the Cloudbrowser Console and resume the selected Chrome first.",
    "browser_selection_required": SELECTION_EXPIRED,
    "invalid_session": SELECTION_EXPIRED,
    "mcp_session_required": SELECTION_EXPIRED,
    "runtime_changed": SELECTION_EXPIRED,
    "session_access_denied": "Select the browser again with the API token used by this Dify workflow.",
    "session_busy": "Wait for the current browser action to finish. Run actions on one session sequentially.",
    "session_capacity": "Cloudbrowser has reached its browser connection limit. Try again shortly.",
    "destination_not_allowed": "Use a website enabled for Cloudbrowser MCP, such as https://cloudbrowser.tv.",
    "invalid_arguments": "Check the tool inputs and try again.",
    "operation_failed": "The browser operation failed. Check the Chrome desktop in Live View.",
}


class CloudbrowserError(ValueError):
    pass


def _request(token: str | None, method: str, *, payload=None, session=None) -> httpx.Response:
    token = token.strip() if isinstance(token, str) else ""
    if not token or len(token) > 8192 or not token.isascii() or not all(33 <= ord(char) <= 126 for char in token):
        raise CloudbrowserError(ERROR_MESSAGES["invalid_token"])

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json, text/event-stream",
    }
    if session is not None:
        headers["Mcp-Session-Id"] = session
    try:
        # The hosted endpoint returns JSON for POSTs. Keep credentials on this host.
        return httpx.request(method, MCP_URL, headers=headers, json=payload, timeout=TIMEOUT, follow_redirects=False)
    except httpx.RequestError:
        raise CloudbrowserError(UNAVAILABLE) from None


def _http_error(response: httpx.Response, *, has_session=False) -> str:
    if response.status_code == 401:
        return ERROR_MESSAGES["invalid_token"]
    if response.status_code == 403:
        return "Cloudbrowser denied access. Check the token scopes and browser workspace."
    if response.status_code == 404:
        return SELECTION_EXPIRED if has_session else "Cloudbrowser MCP or the requested browser could not be found."
    if response.status_code == 409:
        return ERROR_MESSAGES["session_busy"]
    if response.status_code == 413:
        return "The tool input is too large. Send less text and try again."
    if response.status_code == 429:
        return "Cloudbrowser rate limited the request. Wait before trying again."
    if response.status_code >= 500:
        return UNAVAILABLE
    return INVALID_RESPONSE


def call_tool(token: str | None, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    # Cloudbrowser accepts independent calls. Playwright calls carry the explicit
    # selection token, which also routes them to the pod that owns the attachment.
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    response = _request(token, "POST", payload=payload)
    try:
        envelope = response.json()
    except ValueError:
        envelope = None
    if isinstance(envelope, dict):
        result = envelope.get("result")
        if isinstance(result, dict) and result.get("isError") is True:
            details = result.get("structuredContent")
            code = details.get("code") if isinstance(details, dict) else None
            if isinstance(code, str) and code in ERROR_MESSAGES:
                raise CloudbrowserError(ERROR_MESSAGES[code])
            raise CloudbrowserError(
                _http_error(response) if not response.is_success else ERROR_MESSAGES["operation_failed"]
            )
        if response.is_success and isinstance(result, dict) and isinstance(result.get("content"), list):
            return result
    if not response.is_success:
        raise CloudbrowserError(_http_error(response, has_session="cloudbrowserSession" in arguments))
    raise CloudbrowserError(INVALID_RESPONSE)


def selection_token(value: Any) -> str:
    if not isinstance(value, str) or not 1 <= len(value) <= 768 or not value.isascii():
        raise CloudbrowserError("Connect the Browser session output from Select browser.")
    if not all(33 <= ord(char) <= 126 for char in value):
        raise CloudbrowserError("Connect the Browser session output from Select browser.")
    return value


def disconnect(token: str | None, session: str) -> None:
    response = _request(token, "DELETE", session=selection_token(session))
    if response.status_code != 204:
        raise CloudbrowserError(_http_error(response, has_session=True))
