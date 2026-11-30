import base64
import re

from cloudbrowser_mcp import (
    INVALID_RESPONSE,
    CloudbrowserError,
    call_tool,
    selection_token,
)


def browser_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"br_[a-f0-9]{32}", value):
        raise CloudbrowserError("Choose a browser ID from List browsers or the Cloudbrowser Console.")
    return value


def structured_result(result):
    data = result.get("structuredContent")
    if not isinstance(data, dict):
        raise CloudbrowserError(INVALID_RESPONSE)
    return data


class BrowserAction:
    tool_name: str
    parameters: tuple[str, ...] = ()

    def arguments(self, parameters):
        return {name: parameters[name] for name in self.parameters if parameters.get(name) not in (None, "")}

    def _invoke(self, parameters):
        session = selection_token(parameters.get("browser_session"))
        result = call_tool(self.runtime.credentials.get("api_token"), self.tool_name, {
            **self.arguments(parameters),
            "cloudbrowserSession": session,
        })
        for block in result["content"]:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "text" and isinstance(block.get("text"), str):
                yield self.create_text_message(block["text"])
            elif block.get("type") == "image" and block.get("mimeType") in ("image/png", "image/jpeg", "image/webp"):
                try:
                    image = base64.b64decode(block["data"], validate=True)
                except (KeyError, TypeError, ValueError):
                    raise CloudbrowserError(INVALID_RESPONSE) from None
                yield self.create_blob_message(image, meta={"mime_type": block["mimeType"]})
