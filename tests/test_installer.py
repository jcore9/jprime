"""Installer, validator, and SDD script tests. Each test runs against a throwaway HOME or repo.

Run: python3 -m unittest discover -s tests -v
"""
import importlib.machinery
import importlib.util
import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TOOL = REPO / "tools" / "jprime"
EVAL_TOOL = REPO / "tools" / "eval-routing"
REVIEW_PKG = REPO / "skills" / "jprime-subagent-driven-development" / "scripts" / "review-package"
SKILLS = sorted(p.name for p in (REPO / "skills").iterdir() if (p / "SKILL.md").exists())

SETTINGS = {"enabledPlugins": {"t3-pstack@t3-pstack": True}, "theme": "dark"}
CODEX_TOML = """model = "gpt-6.2-sol"

[marketplaces.t3-pstack]
source_type = "git"
source = "https://github.com/chhoumann/t3-pstack.git"

[plugins."t3-pstack@t3-pstack"]
enabled = true

[hooks.state]
"""
SHEET = "feature: claudeAgent/claude-sonnet-5-5 effort=medium\nsession hook: on\n"


class InstallerTest(unittest.TestCase):
    def setUp(self):
        self.home = Path(tempfile.mkdtemp(prefix="jprime-test-"))
        self.env = {k: v for k, v in os.environ.items()
                    if k not in {"XDG_CONFIG_HOME", "XDG_STATE_HOME", "CLAUDE_CONFIG_DIR", "CODEX_HOME", "OPENCODE_CONFIG_DIR"}}
        self.env["HOME"] = str(self.home)
        (self.home / ".claude").mkdir()
        (self.home / ".claude/settings.json").write_text(json.dumps(SETTINGS, indent=2) + "\n")
        (self.home / ".codex").mkdir()
        (self.home / ".codex/config.toml").write_text(CODEX_TOML)
        (self.home / ".config/t3-pstack").mkdir(parents=True)
        (self.home / ".config/t3-pstack/models.md").write_text(SHEET)
        (self.home / ".claude/t3-pstack-models.md").symlink_to(self.home / ".config/t3-pstack/models.md")
        (self.home / ".codex/AGENTS.md").write_text("# My Codex rules\n\nBe terse.\n")

    def tearDown(self):
        shutil.rmtree(self.home)

    def run_tool(self, *args, ok=True, tool=TOOL):
        r = subprocess.run([str(tool), *args], env=self.env, capture_output=True, text=True)
        if ok and r.returncode:
            self.fail(f"jprime {' '.join(args)} failed ({r.returncode}):\n{r.stdout}\n{r.stderr}")
        return r

    def snapshot(self):
        out = {}
        for p in sorted(self.home.rglob("*")):
            rel = str(p.relative_to(self.home))
            if rel.startswith(".local/state/jprime"):
                continue
            if p.is_symlink():
                out[rel] = "link:" + os.readlink(p)
            elif p.is_file():
                out[rel] = p.read_text()
        return out

    def skill_dirs(self):
        return [self.home / ".claude/skills", self.home / ".agents/skills", self.home / ".gemini/config/skills",
                self.home / ".config/opencode/skills"]

    def test_install_links_every_skill_for_every_provider(self):
        self.run_tool("install")
        for d in self.skill_dirs():
            for name in SKILLS:
                link = d / name
                self.assertTrue(link.is_symlink(), link)
                self.assertEqual(Path(os.readlink(link)), REPO / "skills" / name)
                self.assertTrue((link / "SKILL.md").is_file())

    def test_install_adds_bootstrap_and_keeps_existing_rules(self):
        self.run_tool("install")
        agents = (self.home / ".codex/AGENTS.md").read_text()
        self.assertTrue(agents.startswith("# My Codex rules\n\nBe terse.\n"))
        self.assertIn("<!-- jprime:begin", agents)
        self.assertIn("using-jprime", agents)
        for f in (".claude/CLAUDE.md", ".gemini/GEMINI.md", ".config/opencode/AGENTS.md"):
            self.assertIn("<!-- jprime:end -->", (self.home / f).read_text())

    def test_opencode_only_install_update_uninstall(self):
        config = self.home / "custom-config"
        self.env["XDG_CONFIG_HOME"] = str(config)
        root = config / "opencode"
        root.mkdir(parents=True)
        rules = root / "AGENTS.md"
        original = "# Personal instructions\n"
        rules.write_text(original)
        settings = root / "opencode.jsonc"
        settings.write_text('{ // keep settings\n}\n')
        before = self.snapshot()
        self.run_tool("install", "opencode", "--dry-run")
        self.assertEqual(before, self.snapshot())
        self.run_tool("install", "opencode")
        self.assertTrue(rules.read_text().startswith(original))
        self.assertIn("using-jprime", rules.read_text())
        for name in SKILLS:
            self.assertEqual((root / "skills" / name).resolve(), REPO / "skills" / name)
        self.assertFalse((self.home / ".claude/skills").exists())
        self.assertFalse((self.home / ".agents/skills").exists())
        self.assertFalse((self.home / ".gemini/config/skills").exists())
        first = self.snapshot()
        self.run_tool("update", "--tool", "opencode", "--no-pull")
        self.assertEqual(first, self.snapshot())
        self.run_tool("uninstall")
        self.assertEqual(rules.read_text(), original)
        self.assertEqual(settings.read_text(), '{ // keep settings\n}\n')
        self.assertFalse((root / "skills/using-jprime").exists())

    def test_opencode_config_override_and_restore(self):
        root = self.home / "custom-opencode"
        self.env["OPENCODE_CONFIG_DIR"] = str(root)
        root.mkdir()
        rules = root / "AGENTS.md"
        rules.write_text("# My rules\n")
        self.run_tool("install", "--providers", "opencode")
        self.assertTrue((root / "skills/using-jprime").is_symlink())
        self.run_tool("restore")
        self.assertEqual(rules.read_text(), "# My rules\n")
        self.assertFalse((root / "skills/using-jprime").exists())

    def test_t3_tool_targets_existing_providers_only(self):
        self.run_tool("install", "t3")
        for d in self.skill_dirs()[:-1]:
            self.assertTrue((d / "using-jprime").is_symlink())
        self.assertFalse(self.skill_dirs()[-1].exists())

    def test_conflicting_tool_selection_is_rejected(self):
        before = self.snapshot()
        r = self.run_tool("install", "opencode", "--providers", "codex", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(before, self.snapshot())

    def test_install_is_idempotent(self):
        self.run_tool("install")
        first = self.snapshot()
        self.run_tool("install")
        self.assertEqual(first, self.snapshot())
        self.assertEqual((self.home / ".codex/AGENTS.md").read_text().count("jprime:begin"), 1)

    def test_existing_skill_with_same_name_is_preserved_and_skips_bootstrap(self):
        mine = self.home / ".claude/skills/using-jprime"
        mine.mkdir(parents=True)
        (mine / "SKILL.md").write_text("mine")
        r = self.run_tool("install")
        self.assertIn("conflict", r.stdout)
        self.assertIn("skipped bootstrap for claude", r.stdout)
        self.assertEqual((mine / "SKILL.md").read_text(), "mine")
        self.assertFalse(mine.is_symlink())
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def test_repo_move_relinks_owned_skills(self):
        self.run_tool("install")
        moved = Path(tempfile.mkdtemp(prefix="jprime-moved-"))
        try:
            shutil.copytree(REPO, moved / "repo", ignore=shutil.ignore_patterns(".git"))
            r = self.run_tool("install", tool=moved / "repo/tools/jprime")
            self.assertNotIn("conflict:", r.stdout)
            for d in self.skill_dirs():
                self.assertEqual(Path(os.readlink(d / "using-jprime")), moved / "repo/skills/using-jprime")
        finally:
            shutil.rmtree(moved)

    def test_install_creates_model_preferences_once_and_rejects_dangling_link(self):
        dangling = self.home / ".config/jprime/models.md"
        dangling.parent.mkdir(parents=True)
        dangling.symlink_to(self.home / "nonexistent-models.md")
        r = self.run_tool("install")
        self.assertIn("dangling symlink", r.stdout)
        self.assertFalse((self.home / "nonexistent-models.md").exists())
        dangling.unlink()
        self.run_tool("install")
        self.assertTrue(dangling.is_file())
        dangling.write_text("reviewer: codex/gpt-6.2-sol reasoningEffort=high\n")
        self.run_tool("install")
        self.assertEqual(dangling.read_text(), "reviewer: codex/gpt-6.2-sol reasoningEffort=high\n")

    def test_write_file_preserves_private_permissions(self):
        settings = self.home / ".claude/settings.json"
        os.chmod(settings, 0o600)
        self.run_tool("pstack", "disable")
        self.assertEqual(stat.S_IMODE(settings.stat().st_mode), 0o600)

    def test_dry_run_changes_nothing(self):
        before = self.snapshot()
        r = self.run_tool("install", "--dry-run")
        self.assertIn("would link", r.stdout)
        self.assertNotIn("bootstrap block written", r.stdout)
        self.assertEqual(before, self.snapshot())

    def test_uninstall_removes_only_jprime_changes(self):
        self.run_tool("install")
        agents = self.home / ".codex/AGENTS.md"
        agents.write_text(agents.read_text() + "\nAdded after install.\n")
        self.run_tool("uninstall")
        for d in self.skill_dirs():
            self.assertFalse(any(p.is_symlink() for p in d.iterdir()) if d.exists() else False)
        text = agents.read_text()
        self.assertNotIn("jprime:begin", text)
        self.assertIn("Be terse.", text)
        self.assertIn("Added after install.", text)
        self.assertFalse((self.home / ".claude/CLAUDE.md").exists())

    def test_restore_returns_every_file_to_its_original_state(self):
        before = self.snapshot()
        self.run_tool("install")
        self.run_tool("pstack", "disable")
        self.run_tool("restore")
        after = self.snapshot()
        after.pop(".config/jprime/models.md", None)
        for d in (".claude/skills", ".agents/skills", ".gemini/config/skills", ".agents", ".gemini/config",
                  ".gemini", ".config/jprime"):
            after.pop(d, None)
        self.assertEqual(before, after)

    def test_targeted_restore_keeps_unrelated_install_links(self):
        self.run_tool("install")
        self.run_tool("pstack", "disable")
        snaps = self.run_tool("restore", "--list").stdout.strip().splitlines()
        pstack_snap = [line.split()[0] for line in snaps if "pstack-disable" in line][-1]
        self.run_tool("restore", "--backup", pstack_snap)
        # pstack restored, jprime skill links and bootstrap still intact!
        self.assertTrue((self.home / ".claude/skills/using-jprime").is_symlink())
        self.assertIn("jprime:begin", (self.home / ".claude/CLAUDE.md").read_text())
        self.assertIn("claude: enabled", self.run_tool("pstack", "status").stdout)

    def test_restore_refuses_to_overwrite_repointed_symlink(self):
        real_a = self.home / "real-a.md"
        real_b = self.home / "real-b.md"
        real_a.write_text("# A\n")
        real_b.write_text("# B\n")
        rules = self.home / ".claude/CLAUDE.md"
        rules.symlink_to(real_a)
        self.run_tool("install")
        rules.unlink()
        rules.symlink_to(real_b)
        r = self.run_tool("restore", ok=False)
        self.assertEqual(r.returncode, 1)
        self.assertIn("conflict:", r.stdout)
        self.assertEqual(real_b.read_text(), "# B\n")

    def test_pstack_disable_and_enable_roundtrip_and_indented_toml(self):
        indented = """[plugins."t3-pstack@t3-pstack"]
  enabled = true

  [plugins."other@other"]
  enabled = true
"""
        (self.home / ".codex/config.toml").write_text(indented)
        r = self.run_tool("pstack", "status")
        self.assertIn("claude: enabled", r.stdout)
        self.assertIn("codex: enabled", r.stdout)
        self.run_tool("pstack", "disable")
        settings = json.loads((self.home / ".claude/settings.json").read_text())
        self.assertIs(settings["enabledPlugins"]["t3-pstack@t3-pstack"], False)
        self.assertEqual(settings["theme"], "dark")
        toml = (self.home / ".codex/config.toml").read_text()
        self.assertIn('[plugins."t3-pstack@t3-pstack"]\n  enabled = false', toml)
        self.assertIn('[plugins."other@other"]\n  enabled = true', toml)
        self.assertIn("session hook: off", (self.home / ".config/t3-pstack/models.md").read_text())
        self.assertTrue((self.home / ".claude/t3-pstack-models.md").is_symlink())
        self.run_tool("pstack", "enable")
        self.assertEqual((self.home / ".codex/config.toml").read_text(), indented)
        self.assertEqual((self.home / ".config/t3-pstack/models.md").read_text(), SHEET)

    def test_pstack_detects_legacy_provider_sheet_when_xdg_absent(self):
        (self.home / ".config/t3-pstack/models.md").unlink()
        (self.home / ".claude/t3-pstack-models.md").unlink()
        legacy = self.home / ".claude/t3-pstack-models.md"
        legacy.write_text(SHEET)
        self.assertIn("session-hook: enabled", self.run_tool("pstack", "status").stdout)
        self.run_tool("pstack", "disable")
        self.assertIn("session hook: off", legacy.read_text())

    def test_codex_agents_override_becomes_effective_rules(self):
        override = self.home / ".codex/AGENTS.override.md"
        override.write_text("# Override\n")
        self.run_tool("install")
        self.assertIn("jprime:begin", override.read_text())
        self.assertNotIn("jprime:begin", (self.home / ".codex/AGENTS.md").read_text())
        self.run_tool("pstack", "disable")
        r = self.run_tool("doctor")
        self.assertIn("overrides AGENTS.md", r.stdout)

    def test_doctor_reports_pstack_conflict_and_t3_antigravity_profile(self):
        profile = self.home / ".t3/userdata/providers/antigravity/abcdef123456"
        (profile / "config").mkdir(parents=True)
        self.run_tool("install")
        r = self.run_tool("doctor", ok=False)
        self.assertIn("t3-pstack still active", r.stdout)
        self.assertIn("GEMINI.md not linked yet", r.stdout)
        (profile / "config/skills").symlink_to(self.home / ".gemini/config/skills")
        (profile / "GEMINI.md").symlink_to(self.home / ".gemini/GEMINI.md")
        self.run_tool("pstack", "disable")
        r = self.run_tool("doctor")
        self.assertIn("0 warning(s)", r.stdout)

    def test_stale_link_for_removed_skill_is_cleaned(self):
        self.run_tool("install")
        stale = self.home / ".claude/skills/jprime-removed-skill"
        stale.symlink_to(REPO / "skills" / "jprime-removed-skill")
        state = self.home / ".local/state/jprime/state.json"
        data = json.loads(state.read_text())
        data["links"].append(str(stale))
        state.write_text(json.dumps(data))
        self.run_tool("install")
        self.assertFalse(stale.is_symlink())


class ValidateAndScriptsTest(unittest.TestCase):
    def test_repository_validates(self):
        r = subprocess.run([str(TOOL), "validate"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_validator_catches_broken_skill_and_missing_router(self):
        tmp = Path(tempfile.mkdtemp(prefix="jprime-repo-"))
        try:
            shutil.copytree(REPO, tmp / "repo", ignore=shutil.ignore_patterns(".git"))
            bad = tmp / "repo/skills/jprime-broken"
            bad.mkdir()
            (bad / "SKILL.md").write_text("---\nname: Wrong_Name\ndescription: x\n---\nSee [x](missing.md) and jprime-nope.\n")
            shutil.rmtree(tmp / "repo/skills/using-jprime")
            r = subprocess.run([str(tmp / "repo/tools/jprime"), "validate"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            for needle in (
                "missing required router skill 'using-jprime'",
                "rules/bootstrap.md: unknown skill 'using-jprime'",
                "does not match directory",
                "broken link missing.md",
                "unknown skill 'jprime-nope'",
            ):
                self.assertIn(needle, r.stdout)
        finally:
            shutil.rmtree(tmp)

    def test_review_package_worktree_mode_handles_uncommitted_and_untracked(self):
        tmp = Path(tempfile.mkdtemp(prefix="jprime-sdd-"))
        try:
            subprocess.run(["git", "init", "-q"], cwd=tmp, check=True)
            (tmp / "a.txt").write_text("v1\n")
            (tmp / "plan.md").write_text("# Plan\n\n### Task 1: Demo\n")
            subprocess.run(["git", "add", "-A"], cwd=tmp, check=True)
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init"], cwd=tmp, check=True)
            base = subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp, capture_output=True, text=True, check=True).stdout.strip()
            # Uncommitted edit + untracked file with BASE == HEAD
            (tmp / "a.txt").write_text("v2\n")
            (tmp / "new.txt").write_text("hello\n")
            r = subprocess.run(["bash", str(REVIEW_PKG), "-C", str(tmp), str(tmp / "plan.md"), base, "WORKTREE"],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            out_path = Path(r.stdout.split("wrote ")[1].split(":")[0])
            content = out_path.read_text()
            self.assertIn("+v2", content)
            self.assertIn("new.txt", content)
            self.assertIn("+hello", content)
        finally:
            shutil.rmtree(tmp)

    def test_eval_routing_grader_checks_exact_catalog_and_cli_errors(self):
        loader = importlib.machinery.SourceFileLoader("eval_routing", str(EVAL_TOOL))
        spec = importlib.util.spec_from_loader("eval_routing", loader)
        mod = importlib.util.module_from_spec(spec)
        loader.exec_module(mod)
        catalog = set(SKILLS)
        disc = {"id": "discovery", "kind": "discovery", "min_skills": 20}
        # Rejects invented names and missing using-jprime
        fake = [f"jprime-fake-{i}" for i in range(25)]
        ok, why = mod.grade(disc, json.dumps({"skills": fake}), catalog, rc=0)
        self.assertFalse(ok)
        self.assertTrue(any("missing using-jprime" in w for w in why))
        self.assertTrue(any("invented" in w for w in why))
        # Rejects non-zero CLI exit even if stdout contains valid JSON
        ok, why = mod.grade(disc, json.dumps({"skills": sorted(catalog)}), catalog, rc=1)
        self.assertFalse(ok)
        # Accepts exact catalog
        ok, why = mod.grade(disc, json.dumps({"skills": sorted(catalog)}), catalog, rc=0)
        self.assertTrue(ok, why)


if __name__ == "__main__":
    unittest.main()
