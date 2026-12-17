# Skill history

## 2026-10-30T14:38:37+08:00

Reason: Initial global Codex skills collection and maintenance workflow

Evidence: User requested global skills versioning and continuous improvement in personal GitHub repository

Validation: 42 user skills passed validator in UTF-8 mode; 2 exporter tests passed

- antislop 1.0.0
- antislop-code 1.0.0
- antislop-copywriting 1.0.0
- antislop-human 1.0.0
- antislop-layoutmobile 1.0.0
- antislop-ui 1.0.0
- brainstorming 1.0.0
- diagnosing-superpowers 1.0.0
- dispatching-parallel-agents 1.0.0
- executing-plans 1.0.0
- finishing-a-development-branch 1.0.0
- memorycore 1.0.0
- memorycore-auto-commit 1.0.0
- memorycore-check-reminders 1.0.0
- memorycore-forge-skill 1.0.0
- memorycore-image-generation 1.0.0
- memorycore-image-prompt 1.0.0
- memorycore-interactive-story 1.0.0
- memorycore-library 1.0.0
- memorycore-log-decision 1.0.0
- memorycore-manage-project 1.0.0
- memorycore-memory-compaction 1.0.0
- memorycore-mulahazah 1.0.0
- memorycore-observation 1.0.0
- memorycore-post-mortem 1.0.0
- memorycore-save-diary 1.0.0
- memorycore-session-briefing 1.0.0
- memorycore-song-creation 1.0.0
- memorycore-topic-diary 1.0.0
- memorycore-video-generation 1.0.0
- memorycore-work-plan 1.0.0
- receiving-code-review 1.0.0
- requesting-code-review 1.0.0
- skill-maintenance 1.0.0
- subagent-driven-development 1.0.0
- systematic-debugging 1.0.0
- test-driven-development 1.0.0
- using-git-worktrees 1.0.0
- using-superpowers 1.0.0
- verification-before-completion 1.0.0
- writing-plans 1.0.0
- writing-skills 1.0.0

## 2026-10-30T14:38:54+08:00

Reason: Use UTF-8 for Windows skill validation

Evidence: Default Windows code page failed to decode Unicode in five installed upstream skills; UTF-8 validation succeeded

Validation: All 42 skills validated in UTF-8 mode; maintenance skill revalidated

- skill-maintenance 1.0.1

## 2026-10-30T14:41:49+08:00

Reason: Support authorized GitHub app publication when Git credentials lack access

Evidence: Git push returned 403 for izzuddin-banan; connected GitHub owner successfully published collection

Validation: Maintenance skill validated; 2 exporter tests passed; connected GitHub main publication confirmed

- skill-maintenance 1.0.2

## 2026-10-31T11:53:39+08:00

Reason: Guard Android test installs against data loss

Evidence: Observed Flutter uninstall fallback after a version downgrade despite no-uninstall; no data-preservation claim can rely on that flag.

Validation: Skill frontmatter valid; actual failure baseline; fresh-context scenario refused downgrade and required verified backup/signing checks.

- verification-before-completion 1.0.1

## 2026-12-17T12:21:47+08:00

Reason: Add product design, motion and engineering delivery skills with guarded installation

Evidence: The shared collection had critique skills, fixed machine paths and an export-only workflow

Validation: Eight unit tests passed, covering export, secrets, versioning, install, conflicts, rollback and synthetic MemoryCore paths

- animate 1.0.0
- engineering-delivery 1.0.0
- memorycore 1.0.1
- memorycore-auto-commit 1.0.1
- memorycore-check-reminders 1.0.1
- memorycore-forge-skill 1.0.1
- memorycore-image-generation 1.0.1
- memorycore-image-prompt 1.0.1
- memorycore-interactive-story 1.0.1
- memorycore-library 1.0.1
- memorycore-log-decision 1.0.1
- memorycore-manage-project 1.0.1
- memorycore-memory-compaction 1.0.1
- memorycore-mulahazah 1.0.1
- memorycore-observation 1.0.1
- memorycore-post-mortem 1.0.1
- memorycore-save-diary 1.0.1
- memorycore-session-briefing 1.0.1
- memorycore-song-creation 1.0.1
- memorycore-topic-diary 1.0.1
- memorycore-video-generation 1.0.1
- memorycore-work-plan 1.0.1
- product-interface-design 1.0.0
- skill-maintenance 1.0.3
