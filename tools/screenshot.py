from dify_plugin import Tool

from tools.common import BrowserAction


class ScreenshotTool(BrowserAction, Tool):
    tool_name = "browser_take_screenshot"
    parameters = ("type", "scale", "element", "target", "fullPage")

    def arguments(self, parameters):
        return {"type": "png", "scale": "css", **super().arguments(parameters)}
