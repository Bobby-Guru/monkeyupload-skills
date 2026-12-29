# Workspace context

Build a private review brief for EACH workspace before changing its documents. Reuse it during that run, refresh it if settings change, and never distribute its contents with the public skill.

| Context | Read and apply | If unavailable |
|---|---|---|
| Identity | Legal entity, identifiers, private/business kind, own organizations | Do not assume the selected workspace is the named buyer, seller or issuer |
| Activities and purpose | Industry, activities, owner descriptions and organizing instructions | Leave business-purpose-dependent classification or tracking unresolved |
| Accounting | Country, framework, reporting currency, fiscal/tax settings and configured codes | Preserve original currency; do not invent conversion, deductibility or tax treatment |
| Catalogues | Current enabled document types, financial categories and applicable tracking options | Use returned IDs; do not create or guess alternatives |
| Workflow | Review rights, required Information, approval rules and filing gates | Read live document workflow; do not treat missing approval context as approval not required |
| AI knowledge | Saved notes, knowledge sources and suggestions visible to this caller, with provenance/freshness | Explicitly state which knowledge was not accessible; use permitted UI or leave affected decisions open |
| Existing human edits | Current manual values, cleared fields, explanations and saved context | Do not overwrite blindly with new extraction guesses |

Use sources according to their role: the user's explicit task controls authorized actions; application permissions and workflow gates control allowed execution; current configured workspace rules guide classification; original document evidence establishes facts; manual corrections require deliberate reconciliation; AI suggestions are proposals. Flag conflicts instead of hiding them.

A connector tool list is not proof of a context reader. At the initial skill release, the known tools expose workspaces, catalogues and per-document information, but a dedicated complete workspace/AI knowledge reader has not been verified. Discover actual support at runtime. Do not claim an AI Brain search or paid analysis occurred when only saved document text was read.

If necessary UI context is not accessible, continue documents whose decisions do not depend on it. Report the exact missing field/source and its consequence. Do not grant yourself workspace settings access or alter rules to make the review succeed.
