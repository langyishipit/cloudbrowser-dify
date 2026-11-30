from dify_plugin import Tool

from tools.common import BrowserAction


class SnapshotTool(BrowserAction, Tool):
    tool_name = "browser_snapshot"
    parameters = ("target", "depth", "boxes")
