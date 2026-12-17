# Accounts and preferences

The user confirms each account label for identification and task tracing. Never infer a Dot account from a GitHub login, commit author, device name or similar work history. Setup begins in read-only mode. A label can be confirmed in chat. Register it only once recording is authorized. Evidence applies only to the account, session and round actually checked.

| Account label or evidence | Identity and read access | Lead contact and reply | Recorder contact and receipt | Actual write and verification |
| --- | --- | --- | --- | --- |

Track each state separately, including messages never forwarded, messages sent without confirmation, actual receipt, a save verified by reopening, and any backend execution. One success proves neither contact across accounts nor authority to replace anyone. Keep only necessary labels and evidence here. Omit emails, screenshots, chat transcripts, internal identifiers and credentials. Use [handoff checks](handoffs.md) for other evidence. Never guess a label or contact another account just to fill a table.

## Workspace preferences

At setup, check existing requirements and suggest a configuration. Save preferences for future conversations only after user confirmation and permission to record. Examples and blank fields grant no authority.

- **Start with solo work.** For a single account, suggest “Personal” as a label. The user decides what Dot may retain routinely, what is limited to a single task and who may read it. Within that scope, save the work and full deliverables. Update follow-ups only if something remains to do. Lookups require no write access.
- **Configure a team when needed.** Dot recommends channels, models and quotas actually available to the current account. The suggested setup uses one advanced model at a high reasoning level for both roles. The lead chooses the level for each temporary assignment. Follow any role-specific settings the user confirms. List unverified capabilities separately. Never switch services or consume unapproved quota automatically.

### Customize the team

The original team specified GPT-6.3 Astra with Ultra reasoning for the lead and recorder. The lead chose reasoning levels for temporary agents on the same model. This is one example. Choose different settings by role or start with Dot alone. Check available options and resolve conflicts with existing instructions first. Edit the [model preferences](rules.md#models-and-usage-limits) and [custom instructions](../custom-instructions.md) in your private copy or ask Dot to preview changes.

```text
For the lead, use [model and reasoning level]. For the recorder, use [model and reasoning level].
Temporary agents use [model]. Let the lead choose their reasoning levels. Approved channels and quotas are [limits].
Check availability. Show me the changes needed in both the workspace preferences and this Dot’s custom instructions.
Preserve my other requirements. Flag conflicts and unavailable options.
Preview only. Wait for my confirmation before saving. Do not delegate.
```

### Confirmed preferences

Record only confirmed items that may be retained. Include the account and scope. Reuse settings until they change.

- Private workspace location, writable directories, revision tracking, recording and sharing permissions, and confidentiality requirements
- Approved team channels, models and reasoning levels under [role and quota rules](rules.md#models-and-usage-limits)
- Usage limits, account-specific exceptions and expiration dates
- Offer a time zone at setup. State the default of Beijing time (UTC+08:00) if none is chosen. Keep the existing workspace zone until a change and its effective time are confirmed. Preserve historical zones. Show the zone and record times to the minute.
