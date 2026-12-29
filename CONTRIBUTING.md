# Maintain the skills

The public source lives here. Keep application code, credentials, real documents, private business rules and task checkpoints out of this repository.

1. Describe the requested behavior with an invented example. Company-specific preferences belong in the workspace.
2. Edit the skill and relevant references. Keep MCP/API first; a signed-in browser covers genuine gaps. Do not expand consent, approval, paid processing or filing authority through instructions.
3. Walk through the scenarios in evals/scenarios.md. For material workflow changes, exercise a disposable permitted fixture before claiming hosted acceptance. Schema checks alone do not prove review quality.
4. Change the version in catalog.json and README.md. Explain the behavior change in the release notes.
5. Run python scripts/validate.py and python scripts/build.py. Inspect the ZIP file list and SHA256SUMS; the archive contains only the skill folder.
6. Commit reviewed source, publish a versioned GitHub release with the generated ZIP and checksums, and update the app's version and verified release links. Never overwrite an existing version with different content.
7. Installed ZIP copies require an explicit update. Git source changes do not automatically update downloaded copies.

Review changes through a pull request where possible. Do not include private evidence in issues or evaluation results. The skill is client independent; browser and connector availability must be discovered in each client.
