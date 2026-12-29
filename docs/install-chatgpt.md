# Use in ChatGPT

Documentation checked 29 December 2026. Features and organization policy vary by client; use the official current documentation linked below if labels differ.

## Install the instructions

For broad web/desktop/mobile distribution, use a ChatGPT plugin that explicitly bundles this skill. A standalone skill and an MCP connection are not automatically the same plugin. Only offer a plugin install link after that plugin is actually published.

In a supported ChatGPT desktop/Codex skill surface, ask Skill Creator or Skill Installer to install `skills/organize-monkeyupload-inbox` from this repository, providing the actual repository URL and an explicit request to install. You can also supply the complete skill-only download and ask to install it. Verify that **MonkeyUpload Inbox Organizer** appears in your skills. A normal file attachment by itself is not proof of installation.

OpenAI currently documents standalone skills for the desktop app, CLI and IDE, and plugin-bundled skills for ChatGPT web, desktop and mobile. Do not promise the same upload button in every surface.

## Connect MonkeyUpload separately

Install/connect the real MonkeyUpload integration using its published connection instructions and your own account. Grant the minimum capabilities for your task. Read-only access is enough for an assessment; changing, recording review, filing and contact changes require their respective permissions and your rights in the app. Do not share a maintainer's account or token.

## Use it

Start a new organizing conversation, select the skill and MonkeyUpload integration, and use the all-Inboxes prompt in the README. First confirm that it can list your workspaces. It should complete pagination and explain any unavailable context or permissions before making dependent decisions.

For unsupported controls, enable the local Chrome/browser integration supported by your ChatGPT surface and sign in to MonkeyUpload. The skill cannot supply a missing browser tool, and it must not silently switch to a cloud browser when you explicitly requested local Chrome.

## Update

Check the released version in Console/Developers or `catalog.json`. Ask to update the existing installed skill from the reviewed release. Refresh the skills page if needed; verify the installed version/source rather than assuming a main-branch change updated your copy. Reopening a chat is not an update mechanism.

Official documentation:
- https://learn.chatgpt.com/docs/build-skills
- https://learn.chatgpt.com/docs/extend/mcp
