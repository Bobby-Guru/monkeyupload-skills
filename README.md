# MonkeyUpload Skills

Reusable instructions for organizing and reviewing MonkeyUpload Inboxes in ChatGPT, Claude and compatible agents. This repository contains skills and documentation, not the MonkeyUpload application or anyone's documents.

**Release 1.0.1:** [Download the skill-only ZIP](https://github.com/Bobby-Guru/monkeyupload-skills/releases/download/v1.0.1/organize-monkeyupload-inbox-1.0.1.zip) · [Release notes and checksums](https://github.com/Bobby-Guru/monkeyupload-skills/releases/tag/v1.0.1)

## Start here

1. Install **MonkeyUpload Inbox Organizer** using the guide for [ChatGPT](docs/install-chatgpt.md) or [Claude](docs/install-claude.md).
2. Connect your own MonkeyUpload MCP account. Choose only the document/contact capabilities needed for the task. Installing the skill does not connect your account or grant access.
3. For controls MCP does not support, make your chosen Chrome browser available and log in to MonkeyUpload there. Chrome access is separate from MCP and depends on your client.
4. Start a separate organizing conversation and select the skill and MonkeyUpload connection.
5. Use one of the prompts below. No engineering handover is needed.

### Review and file all accessible Inboxes

> Use MonkeyUpload Inbox Organizer to organize, review and file all documents in the Inboxes of every workspace I can access. Load each workspace's current business context, accounting rules, available categories and tracking, workflow requirements and saved AI knowledge where available. Inspect the document evidence and correct supported fields. Organize contacts too: check for duplicates, reuse matches, create missing contacts supported by the documents, and select the correct main contact and roles before review and filing. Use my signed-in Chrome browser where needed. Leave uncertain or blocked documents unresolved and report why. Do not approve, pay, delete, change workspace settings, import outside files or start paid reading.

### Start with advice only

> Assess the Inbox of my selected workspace using MonkeyUpload Inbox Organizer. Show proposed corrections and blockers. Do not save changes, record reviews or file anything.

### Resume unfinished work

> Resume the Inbox organizing task from this private checkpoint. Re-read current document states and reconcile pending change request IDs before acting. Continue only the remaining files.

## What the organizer does

- Discovers all accessible workspaces and completes every Inbox page.
- Builds a private review brief for each workspace from the current authorized context.
- Reviews original evidence rather than accepting automatic extraction or categorization blindly.
- Checks type, financial direction, dates, amounts, currency, reference, description, contacts, tracking and applicable tax/split-line requirements.
- Makes supported corrections within the user's instruction and permissions.
- Records review and files only when requested, sufficiently evidenced and allowed by the app's normal gates.
- Keeps an operational progress record and reports unresolved files and unsupported controls.

It does not guarantee that every field can be filled or that every document is ready. Missing evidence, unavailable workspace knowledge, conflicting accounting decisions and required approvals remain visible blockers. Human review by an agent is a delegated review under that user's account, not impersonation of another approver or a substitute for professional accounting judgment.

## How workspace knowledge is combined

The public skill contains the procedure, not a copy of your companies' knowledge. At runtime it reads the selected workspace's current identity, activities, accounting preferences, catalogues, review/approval rules and saved knowledge exposed to the caller. It compares that context with the original document, existing human corrections and automatic suggestions. Rules guide classification; document evidence establishes facts; AI suggestions are not automatically true.

A complete workspace/AI knowledge reader has not been verified in the current MCP tool set. Where a needed source is not exposed, the skill uses authorized ordinary UI access or reports the gap. It never silently claims to have consulted the whole AI Brain. See [workspace context requirements](docs/workspace-context.md).

## MCP and Chrome

MCP supplies the permitted operations. The skill supplies the procedure for using them well. Chrome is a fallback for actual unsupported UI operations, not a way around permissions, read-only consent or unresolved change outcomes. Claude and ChatGPT have different browser integrations; installing this skill does not install a browser connector.

The skill and MCP can be distributed together by a supported client plugin. MCP prompts/resources can also expose guidance to clients that support them, but their presence does not automatically install a skill in every client. Keep these delivery formats derived from the same reviewed source.

## Download and version

Current skill version: **1.0.1**, authored **30 December 2026**. See [catalog.json](catalog.json). This date identifies the release, not the current state of any workspace. Live workspace data is read each run.

The canonical skill source is [skills/organize-monkeyupload-inbox](skills/organize-monkeyupload-inbox). For a single-file explanation, read its [SKILL.md](skills/organize-monkeyupload-inbox/SKILL.md); an installation needs the complete folder, including its references.

Build a portable skill download locally:

```sh
python3 scripts/validate.py
python3 scripts/build.py
```

The build produces a versioned skill ZIP and checksums under `dist/`. Do not upload the entire repository ZIP as a skill: use the skill-only archive. Release downloads are available only after a maintainer actually publishes them; this README does not claim an unpublished release exists.

## Change or improve the skill

Tell the engineering maintainer what should change, with a generic example:

> Update Inbox Organizer: check the document currency against the original before recording review. Preserve it even when the workspace reporting currency differs.

The maintainer edits the source here, checks realistic invented scenarios, increments the version and publishes updated downloads. Console/Admin should display the released version and installation instructions. Installed downloaded copies may require an explicit update; do not assume they track changes to the main branch automatically.

Put company-specific settings in the workspace, not in this public skill. Report an example without real invoices, names, account numbers or private document content. See [contribution and release guide](CONTRIBUTING.md).

## Repository contents

- `skills/`: installable skills and their necessary references.
- `docs/`: human installation, context and maintenance guidance.
- `evals/`: invented read-only scenarios for checking behavior.
- `scripts/`: local validation and deterministic download packaging.
- `catalog.json`: version, scope and release file inventory.

No tokens, signed URLs, customer data or application source belong here. The running application remains the authority for access, review and filing rules. Public source does not grant access to any MonkeyUpload workspace.

License: no open-source license has been selected for this repository yet. Do not assume public visibility grants an unrestricted redistribution license.

