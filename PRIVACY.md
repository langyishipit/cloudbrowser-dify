# Cloudbrowser Dify plugin privacy

The plugin sends the Cloudbrowser API token you enter in Dify's credential settings to `https://cloudbrowser.tv/mcp` for authorization. Depending on the tool, it also sends the browser ID, temporary selection value, page URL, element selector, or text you provide. Cloudbrowser uses those inputs to operate the selected Chrome in your workspace and return the requested result.

Dify receives workspace browser information and, when requested, page content or screenshots. This information can include personal or sensitive data already present in the browser. Dify may keep tool inputs and results in its workflow histories. If you pass those outputs into an LLM or another service, that service receives the data as part of your workflow. Enabling Return session to Agent includes the temporary, credential-bound browser session in the tool result. Keep site passwords in Cloudbrowser Live View.

The plugin keeps no separate persistent store and sends no analytics. Its only direct network destination is Cloudbrowser. Sites opened in Chrome receive the browser requests necessary to load and interact with their pages. See the [Cloudbrowser Privacy Policy](https://cloudbrowser.tv/legal/privacy) and [Dify Privacy Policy](https://dify.ai/legal/privacy-policy) for details about the respective services.

For privacy questions, contact [Cloudbrowser support](mailto:zuch@sandbox0.ai).
