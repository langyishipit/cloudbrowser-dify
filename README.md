# Cloudbrowser for Dify

Connect your Cloudbrowser workspace to Dify. The plugin exposes all 19 tools in the hosted Cloudbrowser MCP catalog and a tool for disconnecting. Open the same Chrome in Live View to see the result or take over.

## Install and authorize

1. If the plugin is available in your Dify Marketplace, install it from **Plugins**. For local testing, download the package from the [plugin releases](https://github.com/langyishipit/cloudbrowser-dify/releases) and import it with **Plugins → Install Plugin → Local Package**. This release package is unsigned. Dify Community Edition administrators who require signature verification can [sign the package for their instance](https://docs.dify.ai/en/develop-plugin/publishing/standards/third-party-signature-verification).
2. Sign in to [Cloudbrowser](https://cloudbrowser.tv/browsers), create or select a browser, and make sure it is running.
3. In Cloudbrowser **API Tokens**, create a token with `browsers:read` and `browsers:operate`. Add `browsers:manage` if the workflow will pause, resume, restart, or fork a browser. See the [API token guide](https://cloudbrowser.tv/docs/api-tokens).
4. In Dify, open **Tools → Cloudbrowser → Authorize**. Paste the token into the credential field. The plugin connects to `https://cloudbrowser.tv/mcp` over HTTPS.

## Run your first workflow

Create a Workflow and add the following connected Tool nodes.

| Node | Inputs and outputs |
| --- | --- |
| **Select browser** | Enter the ID from a running browser's Console URL. To look up IDs first, test **List browsers**. |
| **Open page** | Bind **Browser session** to `Select browser → browser_session`. Enter `https://cloudbrowser.tv/docs/cli` as **Page URL**. |
| **Read page** | Bind **Browser session** to the same selection output. Examine the node's `text` output for the CLI reference heading. |
| **Disconnect tools** | Bind the same session value to release the tool connection after the browser steps finish. |

Add an **Output** node after the browser steps and expose **Read page → text** and **Select browser → live_view_url**. Open the Live View URL while signed in to confirm that the workflow used your Chrome.

**Click element** and **Enter text** accept an element reference from a fresh **Read page** result or a unique selector. **Capture page screenshot** returns an image in the node's `files` output. **List browsers** defaults to 20 browsers per page and exposes `next_cursor` for additional pages.

## Tool catalog

| Use | Tools |
| --- | --- |
| Workspace | List browsers, Select browser, List browser tabs, Inspect browser tab |
| Lifecycle | Manage browser (pause, resume, restart, or fork) |
| Page and tabs | Open page, Go back, Manage tabs, Read page, Wait for page, Capture page screenshot |
| Interaction | Click element, Enter text, Fill form fields, Press key, Select dropdown options, Hover over element, Drag element, Handle dialog |
| Session | Disconnect tools |

**List browser tabs** takes a browser ID and returns tab IDs. Use one with **Inspect browser tab**. **Manage tabs** uses zero-based tab indexes within a selected session. For array inputs such as form fields, option values, or key modifiers, bind a Dify array variable or enter a JSON array where the editor allows a literal.

**Manage browser** returns the operation ID, target browser ID, status, and Live View URL. Reuse the same request ID with the same inputs to check progress or retry. Use a paused source and a new browser name when forking. A fork starts paused by default.

For a Dify Agent that needs to pass the selection between tool calls, enable **Return session to Agent** in **Select browser** tool settings and instruct the agent to pass the returned `browser_session` unchanged. The tool result then includes the temporary, credential-bound session. Keep the session out of chat responses and public workflow outputs.

## Session behavior

- Select the browser at the start of each workflow run. Bind the same `browser_session` value to subsequent tools and run them sequentially. The value is tied to the authorizing token and running browser. Keep it within the workflow.
- If the connection idles for about a minute, expires, or the browser restarts, select it again and take a fresh snapshot. The saved Chrome profile belongs to the browser in your Cloudbrowser workspace.
- Hosted MCP currently allows navigation to `https://cloudbrowser.tv`. Use a running browser whose open tabs are on allowed sites. See the [MCP guide](https://cloudbrowser.tv/docs/mcp).
- When Chrome is paused, resume it in the Cloudbrowser Console before selecting it. Disconnecting releases the tool attachment. Cloudbrowser applies the existing auto-pause settings.
- If a page opens a synchronous JavaScript confirmation and the triggering action times out, resolve the prompt in Live View, select the browser again, and take a new snapshot before proceeding.
- Use the token only in Dify's credential settings. Keep browser sign-in in Live View and keep sensitive page data out of shared exports and workflow logs. See [Privacy](PRIVACY.md).

## Source and packaging

The plugin source is available in the [Cloudbrowser Dify repository](https://github.com/langyishipit/cloudbrowser-dify). Run the [Dify plugin CLI](https://docs.dify.ai/en/develop-plugin/getting-started/cli) from that repository's root.

```sh
dify plugin package . -o ../cloudbrowser-dify-0.2.0.difypkg
```

Contact [Cloudbrowser support](mailto:zuch@sandbox0.ai) with questions about this integration.
