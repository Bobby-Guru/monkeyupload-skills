# Use in Claude

Documentation checked 29 December 2026. Claude surfaces and organization policies differ; follow the current official instructions if labels change.

1. Download the skill-only release ZIP or build it using `python3 scripts/build.py`.
2. Open Claude's Plugins/Skills interface. Current official instructions describe Plugins > Add > Upload plugin, with a legacy Customize > Skills > Create skill > Upload a skill path on some accounts. Upload the ZIP containing the skill folder and enable it.
3. Ensure any required Skills/code-execution capability is enabled by you or your organization. Do not weaken organization policy to install it.
4. Connect your own MonkeyUpload MCP connection separately using the documented supported Claude setup. Installing the skill does not connect MCP or grant workspace permissions.
5. Start an organizing conversation and use the README prompt. Verify workspace access and requested change capabilities.
6. If an unsupported field needs browser interaction, use the authorized browser integration actually available in your Claude product, with the user signed in to MonkeyUpload. Do not assume ChatGPT's Chrome connector is available to Claude. If unavailable, report the operation for manual completion.

For Claude Code, official documentation also supports filesystem skills in the personal or project skills directory. Copy only the complete skill directory, not this whole repository. Use your actual environment's supported installation mechanism.

For updates, replace/update the existing skill with the reviewed version and confirm it is enabled. A manually uploaded ZIP does not automatically follow Git changes. Do not create duplicate installed versions with conflicting instructions.

Official documentation:
- https://support.claude.com/en/articles/12512180-use-skills-in-claude
- https://support.claude.com/en/articles/12512198-how-to-create-custom-skills
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
