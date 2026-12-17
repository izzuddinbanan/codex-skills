# Personal Codex skills

Versioned snapshots of installed user skills: Superpowers, MemoryCore Codex adapters, Anti Slop, personal skill maintenance, product interface design, motion, and cross-layer engineering delivery. Codex system skills, plugin caches, credentials, diaries, session memories, and machine settings are excluded.

## Automatic use and improvement

Codex selects relevant skills by prompt intent in Malay or English. The global instructions in `config/AGENTS.md` load memory and the maintenance skill. The learning loop runs during active Codex tasks: notice an evidenced failure or recurring problem, make a narrow improvement, validate it against the previous behavior, record evidence and validation, then publish it here. This is instruction-based automation, not an unattended background learner. Upstream updates require review before integration; they never overwrite personal improvements automatically.

`versions.json` records each skill's content hash and version. First export starts at 1.0.0; changed skill content increments the patch version. Unchanged content retains its version. `CHANGELOG.md` records the reason, evidence, and validation for each export. Git history preserves prior revisions.

## Publish validated local changes

```powershell
python scripts/sync_skills.py --reason "Describe the improvement" --evidence "Describe the observed problem" --validation "Describe checks actually run" --push
```

Without `--push`, this exports files and updates versions. Add `--dry-run` to report source drift without writing. Use `--source` to name the reviewed source explicitly, particularly on a shared WSL setup. Run `python -m unittest discover -s tests` to check the exporter. The publisher checks the destination, rejects recognizable credentials, refuses missing installed skills and unseen remote commits, and never force-pushes. Review changes before publishing. Credential detection is limited and does not replace review.

On the original installation, Git currently authenticates as a different account without repository write access. Codex can publish through the connected GitHub app as the repository owner. The maintenance skill documents that fallback. The command above needs correct Git credentials for unattended CLI publication; no tokens are stored in this repository.

## Install, verify and roll back

Use Python 3.10 or newer. Work from a reviewed checkout of the intended commit. Set the target to the runtime's actual user skill directory. All commands use explicit direction: the installer reads the repository, and the exporter reads an installed source.

| Runtime | Target |
| --- | --- |
| Windows Codex | `$env:USERPROFILE/.codex/skills`, or the active custom skill root |
| WSL Codex and VS Code | `/mnt/c/Users/izzud/.codex/skills` on the shared installation, or the active native user skill root |
| OpenBot | The selected agent's provider-specific workspace skills folder. For a Codex agent, use its `.agents/skills`. Install selected text skills, and use the application's own integration for managed skills and registry entries. |

```sh
python scripts/install_skills.py check --target "<active skills folder>" --skill product-interface-design
python scripts/install_skills.py install --target "<active skills folder>" --skill product-interface-design --dry-run
python scripts/install_skills.py install --target "<active skills folder>" --skill product-interface-design
python scripts/install_skills.py rollback --target "<active skills folder>" <rollback-id>
```

Omit repeated `--skill` options only if you intend to install the whole collection. For existing installations, pass `--baseline /path/to/prior/versions.json` from the reviewed prior checkout. Only a byte-for-byte match to that baseline can be updated. A conflict aborts the batch and leaves local edits in place. `check` and dry run return status 1 for any missing, updatable or conflicting skill. The installer prints a rollback ID when it changes a folder. Backups are stored under the target directory in `.skill-sync-backups`. Rollback requires that the skills still match the installed versions. An interrupted process that left `.skill-sync-lock` needs manual recovery using the transaction receipt and its staged and original directories before removing the stale lock.

The installer verifies file hashes and copies data. It has no plugin, runtime, or package installation side effects. The new text skills have no executable dependencies, except that MemoryCore path discovery uses Python and rendered UI checks use an available browser. Review the supporting instructions for existing skills before installing third-party packages or tools.

Merge the managed blocks in `config/AGENTS.md` into the active Codex instructions and preserve any surrounding instructions. Personal Windows and WSL runtimes can point to the same skill directory while keeping separate instruction files. Set `MEMORYCORE_ROOT` to an existing store when the default is inappropriate. The resolver follows the installed skill's real path so a WSL symlink into the shared Windows root keeps using the same store. MemoryCore startup and any private checkpoint behavior require a separately configured store.

See [the design source review](config/design-source-review.md) for upstream coverage and [THIRD_PARTY.md](THIRD_PARTY.md) for attribution. Source licenses remain applicable.
