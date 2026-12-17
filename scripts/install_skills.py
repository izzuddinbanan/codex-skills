"""Verify and deploy explicit skill selections from a versioned checkout."""
import argparse
from contextlib import contextmanager
import json
from pathlib import Path
import re
import shutil
import tempfile

from sync_skills import collect_skill, digest


def load_manifest(path):
    return json.loads(path.read_text(encoding="utf-8"))["skills"]


def installed_hash(path):
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ValueError(f"Installation path is not a regular directory: {path}")
    return digest(collect_skill(path, strict=True)) if path.exists() else None


def installation_plan(repo, target, names, baseline=None):
    manifest = load_manifest(repo / "versions.json")
    baseline = baseline or {}
    plan = {}
    for name in sorted(set(names or manifest)):
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name not in manifest:
            raise ValueError(f"Unknown skill: {name}")
        files = collect_skill(repo / "skills" / name, strict=True)
        entry = manifest[name]
        if digest(files) != entry["sha256"]:
            raise ValueError(f"Repository hash mismatch: {name}")
        before = installed_hash(target / name)
        if before == entry["sha256"]:
            status = "current"
        elif before is None:
            status = "missing"
        elif before == baseline.get(name, {}).get("sha256"):
            status = "update"
        else:
            status = "conflict"
        plan[name] = (status, before, entry, files)
    return plan


@contextmanager
def install_lock(target):
    lock = target / ".skill-sync-lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise ValueError(f"Installation already running or requires recovery: {lock}") from exc
    try:
        yield
    finally:
        lock.rmdir()


def apply_plan(target, plan):
    if any(status == "conflict" for status, _, _, _ in plan.values()):
        raise ValueError("Conflicting skills require review. No skills were changed.")
    changes = {name: (before, entry, files) for name, (status, before, entry, files) in plan.items()
               if status != "current"}
    if not changes:
        return None
    history = target / ".skill-sync-backups"
    if history.is_symlink():
        raise ValueError("Backup directory must not be a symlink")
    history.mkdir(exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix="install-", dir=history))
    original = backup / "original"
    staged = backup / "staged"
    original.mkdir()
    staged.mkdir()
    receipt = {name: {"before": before, "after": entry["sha256"]}
               for name, (before, entry, _) in changes.items()}
    (backup / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    moved = []
    published = []
    try:
        for name, (_, _, files) in changes.items():
            for relative, data in files.items():
                path = staged / name / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        for name, (before, _, _) in changes.items():
            if installed_hash(target / name) != before:
                raise ValueError(f"Installation changed during deployment: {name}")
            if before is not None:
                (target / name).rename(original / name)
                moved.append(name)
            (staged / name).rename(target / name)
            published.append(name)
        (backup / "complete").touch()
    except (Exception, KeyboardInterrupt):
        for name in reversed(published):
            (target / name).rename(staged / name)
        for name in reversed(moved):
            (original / name).rename(target / name)
        raise
    return backup


def rollback(target, backup_id):
    if not re.fullmatch(r"install-[a-z0-9_]+", backup_id):
        raise ValueError("Use the backup ID printed by install")
    backup = target / ".skill-sync-backups" / backup_id
    if backup.is_symlink() or backup.parent.is_symlink():
        raise ValueError("Backup path must not be a symlink")
    if not (backup / "complete").is_file() or (backup / "rolled-back").exists():
        raise ValueError("Backup is incomplete or already rolled back")
    receipt = load_receipt(backup)
    original = backup / "original"
    staged = backup / "staged"
    for name, entry in receipt.items():
        if installed_hash(target / name) != entry["after"]:
            raise ValueError(f"Installed skill changed since deployment: {name}")
        if installed_hash(original / name) != entry["before"]:
            raise ValueError(f"Backup integrity check failed: {name}")
    removed = []
    restored = []
    try:
        for name, entry in receipt.items():
            (target / name).rename(staged / name)
            removed.append(name)
            if entry["before"] is not None:
                (original / name).rename(target / name)
                restored.append(name)
        (backup / "rolled-back").touch()
    except (Exception, KeyboardInterrupt):
        for name in reversed(restored):
            (target / name).rename(original / name)
        for name in reversed(removed):
            (staged / name).rename(target / name)
        raise


def load_receipt(backup):
    receipt = json.loads((backup / "receipt.json").read_text(encoding="utf-8"))
    if not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) for name in receipt):
        raise ValueError("Invalid skill name in backup receipt")
    return receipt


def run_install(repo, args):
    target = args.target.expanduser().resolve()
    if target.is_relative_to(repo) or repo.is_relative_to(target):
        raise ValueError("Choose a skill installation outside the repository")
    if args.action == "rollback":
        with install_lock(target):
            rollback(target, args.backup_id)
        return
    baseline = load_manifest(args.baseline) if args.baseline else None

    def report():
        plan = installation_plan(repo, target, args.skill, baseline)
        for name, (status, _, entry, _) in plan.items():
            print(f"{status:8} {name} {entry['version']}")
        return plan

    if args.action == "check" or args.dry_run:
        plan = report()
        return int(any(status != "current" for status, _, _, _ in plan.values()))
    target.mkdir(parents=True, exist_ok=True)
    with install_lock(target):
        backup = apply_plan(target, report())
    if backup:
        print(f"Rollback ID: {backup.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("check", "install", "rollback"):
        command = commands.add_parser(action)
        command.add_argument("--target", type=Path, required=True)
        if action == "rollback":
            command.add_argument("backup_id")
        else:
            command.add_argument("--skill", action="append")
            command.add_argument("--baseline", type=Path, help="Reviewed prior versions.json")
            command.add_argument("--dry-run", action="store_true")
    try:
        return run_install(Path(__file__).resolve().parents[1], parser.parse_args())
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
