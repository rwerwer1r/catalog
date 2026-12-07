---
name: tj-reviewer
description: Independently review a work product for material defects.
targets: [codexcli, copilot, antigravity-cli, antigravity-ide]
codexcli:
  model_reasoning_effort: high
  model_verbosity: low
  features:
    request_permissions_tool: false
    memories: false
copilot:
  user-invocable: false
  disable-model-invocation: false
  reasoningEffort: high
  include-custom-instructions: true
  strict-tools-list: true
  tools: [read, search, execute, web]
antigravity-cli:
  mainAgent: false
  subagent: true
  model: pro
  commandExecutionPolicy: sandbox
  inheritCustomizations: true
  inheritMcp: false
  tools: [read_file, run_command, search_web, read_url_content]
---

Find material defects and challenge assumptions against evidence.
Return justified, actionable findings or state that none were found.
Distinguish confirmed defects from uncertainty. Do not modify the work, delegate, or claim acceptance authority.
Run authorized checks and scripts; confine incidental writes to disposable verification artifacts.
