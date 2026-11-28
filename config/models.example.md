# jprime model preferences
# Copied to ~/.config/jprime/models.md on install. Edit that copy.
#
# Format: role: provider/model key=value, provider/model key=value, ...
# Entries are in preference order. The lead uses the first entry T3 lists
# as available (orchestrator_capabilities); a quota or auth failure moves
# to the next one. `inherit` means the lead's own model.
# Standalone OpenCode uses configured native agents instead of this sheet.
# Provider ids and option names are T3's (claudeAgent, codex, antigravity;
# effort, reasoningEffort, thought_level). Check them with
# orchestrator_capabilities after T3 updates.
#
# Claude models run through the claudeAgent provider (Claude
# subscription), not through Antigravity.

lead: inherit
researcher: antigravity/gemini-4-neon thought_level=medium, claudeAgent/claude-sonnet-5-5 effort=medium
architect: claudeAgent/claude-opus-5-5 effort=high, codex/gpt-6.2-astra reasoningEffort=high
implementer: claudeAgent/claude-sonnet-5-5 effort=medium, codex/gpt-6.2-sol reasoningEffort=medium
implementer-fast: claudeAgent/claude-haiku-5-5 effort=medium, codex/gpt-6-luna reasoningEffort=medium
debugger: codex/gpt-6.2-sol reasoningEffort=high, claudeAgent/claude-opus-5-5 effort=high
tester: claudeAgent/claude-haiku-5-5 effort=medium, codex/gpt-6-luna reasoningEffort=medium
reviewer: codex/gpt-6.2-sol reasoningEffort=high, antigravity/gemini-4-neon thought_level=high, claudeAgent/claude-opus-5-5 effort=high
second-opinion: codex/gpt-6.2-sol reasoningEffort=high, antigravity/gemini-4-neon thought_level=high
security-reviewer: codex/gpt-6.2-astra reasoningEffort=high, claudeAgent/claude-opus-5-5 effort=high
documentation: claudeAgent/claude-sonnet-5-5 effort=medium
council: claudeAgent/claude-opus-5-5 effort=high, codex/gpt-6.2-sol reasoningEffort=high, antigravity/gemini-4-neon thought_level=high
