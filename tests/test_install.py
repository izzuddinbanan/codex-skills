import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
from install_skills import apply_plan, installation_plan, rollback
from sync_skills import collect_skill, digest


class InstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "repo"
        self.target = self.root / "installed"
        self.target.mkdir()
        self.manifest = self.write_skill("example", "Original")

    def write_skill(self, name, content):
        folder = self.source / "skills" / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "SKILL.md").write_text(content, encoding="utf-8")
        manifest = self.source / "versions.json"
        skills = json.loads(manifest.read_text())["skills"] if manifest.exists() else {}
        skills[name] = {"version": "1.0.0", "sha256": digest(collect_skill(folder))}
        manifest.write_text(json.dumps({"skills": skills}), encoding="utf-8")
        return skills

    def plan(self, baseline=None):
        return installation_plan(self.source, self.target, None, baseline)

    def test_install_update_rollback_preserves_unmanaged(self):
        (self.target / "unmanaged").mkdir()
        apply_plan(self.target, self.plan())
        self.assertEqual(self.plan()["example"][0], "current")
        self.write_skill("example", "Upgrade")
        backup = apply_plan(self.target, self.plan(self.manifest))
        self.assertEqual((self.target / "example/SKILL.md").read_text(), "Upgrade")
        rollback(self.target, backup.name)
        self.assertEqual((self.target / "example/SKILL.md").read_text(), "Original")
        self.assertTrue((self.target / "unmanaged").is_dir())

    def test_conflict_blocks_whole_batch(self):
        apply_plan(self.target, self.plan())
        (self.target / "example/local.txt").write_text("local change")
        self.write_skill("new-skill", "New")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            apply_plan(self.target, self.plan(self.manifest))
        self.assertFalse((self.target / "new-skill").exists())

    def test_rollback_refuses_newer_customization(self):
        backup = apply_plan(self.target, self.plan())
        (self.target / "example/SKILL.md").write_text("Local")
        with self.assertRaisesRegex(ValueError, "changed since"):
            rollback(self.target, backup.name)

    def test_failed_second_move_restores_original(self):
        apply_plan(self.target, self.plan())
        self.write_skill("example", "Upgrade")
        self.write_skill("new-skill", "New")
        rename = Path.rename

        def fail_new_move(path, destination):
            if path.name == "new-skill":
                raise OSError("simulated rename failure")
            return rename(path, destination)

        with patch.object(Path, "rename", fail_new_move):
            with self.assertRaisesRegex(OSError, "simulated"):
                apply_plan(self.target, self.plan(self.manifest))
        self.assertEqual((self.target / "example/SKILL.md").read_text(), "Original")
        self.assertFalse((self.target / "new-skill").exists())

    def test_detects_repository_tampering(self):
        (self.source / "skills/example/SKILL.md").write_text("Tampered")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            self.plan()

    def test_memorycore_synthetic_store(self):
        resolver = REPO / "skills/memorycore/resolve_root.py"
        store = self.root / "synthetic memory"
        sessions = store / "projects/sessions"
        sessions.mkdir(parents=True)
        (store / "master-memory.md").write_text("Synthetic startup context")
        (sessions / "example-a3d5.md").write_text("Synthetic checkpoint")
        env = dict(os.environ, MEMORYCORE_ROOT=str(store))
        output = subprocess.check_output([sys.executable, str(resolver)], env=env, text=True)
        resolved = Path(output.strip())
        self.assertEqual(resolved, store.resolve())
        self.assertEqual((resolved / "master-memory.md").read_text(), "Synthetic startup context")
        self.assertEqual((resolved / "projects/sessions/example-a3d5.md").read_text(), "Synthetic checkpoint")


if __name__ == "__main__":
    unittest.main()
