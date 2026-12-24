from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest


REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "bin" / "agentsctl"


class AgentsctlTest(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.repo = root / "repo"
        self.home = root / "home"

        (self.repo / "bin").mkdir(parents=True)
        self.home.mkdir()
        shutil.copy2(SCRIPT, self.repo / "bin" / "agentsctl")

        self.write(
            "skills/alpha/SKILL.md",
            """\
            ---
            name: alpha
            ---
            # Alpha
            """,
        )
        self.write(
            "skills/alpha/scripts/tool",
            "#!/bin/sh\necho alpha\n",
        )
        self.write(
            "skills/beta/SKILL.md",
            """\
            ---
            name: beta
            disable-model-invocation: true
            ---
            # Beta
            """,
        )
        self.write(
            "skills/gamma/SKILL.md",
            """\
            ---
            name: gamma
            ---
            # Gamma
            """,
        )
        self.write("instructions/first.md", "First\n")
        self.write("instructions/second.md", "Second\n")
        self.write_profile(
            "base",
            """\
            [skills]
            alpha = {}
            beta = { auto_invoke = false }
            """,
        )
        self.write_host(
            "test",
            """\
            [pi]
            profiles = ["base"]
            instructions = ["first.md", "second.md"]

            [codex]
            profiles = ["base"]
            """,
        )

    def write(self, relative: str, content: str) -> Path:
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).lstrip(), encoding="utf-8")
        return path

    def write_profile(self, name: str, content: str) -> None:
        self.write(f"profiles/{name}.toml", content)

    def write_host(self, name: str, content: str) -> None:
        self.write(f"hosts/{name}.toml", content)

    def run_tool(
        self, *args: str, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        environment = os.environ.copy()
        environment["HOME"] = str(self.home)
        result = subprocess.run(
            [sys.executable, str(self.repo / "bin" / "agentsctl"), *args],
            cwd=self.repo,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        if check and result.returncode != 0:
            self.fail(
                f"agentsctl {' '.join(args)} failed with "
                f"{result.returncode}:\n{result.stdout}\n{result.stderr}"
            )
        return result

    def assert_symlink(self, link: Path, target: Path) -> None:
        self.assertTrue(link.is_symlink(), f"not a symlink: {link}")
        self.assertEqual(link.readlink(), target)

    def test_check_validates_configuration(self) -> None:
        result = self.run_tool("check")
        self.assertIn("Configuration validation passed.", result.stdout)

        cases = (
            (
                "[skills.alpha]\nunknown = true\n",
                "",
                "unknown fields",
            ),
            (
                "[skills.missing]\n",
                "",
                "no such skill",
            ),
            (
                '[skills.alpha]\nauto_invoke = "no"\n',
                "",
                "must be a boolean",
            ),
            (
                "[skills.alpha]\n",
                '[pi]\nprofiles = ["missing"]\n',
                "unknown profile",
            ),
            (
                "[skills.alpha]\n",
                '[pi]\ninstructions = ["missing.md"]\n',
                "no such instructions",
            ),
        )
        for profile, host, expected in cases:
            with self.subTest(expected=expected):
                self.write_profile("base", profile)
                self.write_host("test", host)
                result = self.run_tool("check", check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stderr)

    def test_profiles_and_host_settings_merge_by_field(self) -> None:
        self.write_profile(
            "base",
            """\
            [skills]
            alpha = { auto_invoke = false }
            beta = {}
            """,
        )
        self.write_profile(
            "extra",
            """\
            [skills]
            alpha = {}
            beta = { auto_invoke = false }
            """,
        )
        self.write_host(
            "test",
            """\
            [pi]
            profiles = ["base", "extra"]

            [pi.skills]
            alpha = { auto_invoke = true }
            gamma = {}

            [codex]
            profiles = ["base", "extra"]
            """,
        )

        self.run_tool("apply", "test")

        pi_alpha = (
            self.repo / "out" / "pi" / "skills" / "alpha" / "SKILL.md"
        ).read_text(encoding="utf-8")
        pi_beta = (
            self.repo / "out" / "pi" / "skills" / "beta" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertNotIn("disable-model-invocation", pi_alpha)
        self.assertEqual(pi_beta.count("disable-model-invocation:"), 1)
        self.assertTrue(
            (self.repo / "out" / "pi" / "skills" / "gamma" / "SKILL.md").is_file()
        )

        codex_alpha = (
            self.repo
            / "out"
            / "codex"
            / "skills"
            / "alpha"
            / "agents"
            / "openai.yaml"
        )
        codex_beta = (
            self.repo
            / "out"
            / "codex"
            / "skills"
            / "beta"
            / "agents"
            / "openai.yaml"
        )
        self.assertEqual(
            codex_alpha.read_text(encoding="utf-8"),
            "policy:\n  allow_implicit_invocation: false\n",
        )
        self.assertTrue(codex_beta.is_file())

    def test_apply_renders_output_and_transforms(self) -> None:
        self.write("skills/alpha/__pycache__/ignored.pyc", "ignored")

        self.run_tool("apply", "test")

        output = self.repo / "out"
        self.assertEqual(
            (output / "pi" / "APPEND_SYSTEM.md").read_text(encoding="utf-8"),
            "First\n\nSecond\n",
        )
        self.assertTrue(
            (output / "pi" / "skills" / "alpha" / "scripts" / "tool").is_file()
        )
        self.assertFalse(
            (output / "pi" / "skills" / "alpha" / "__pycache__").exists()
        )
        self.assertIn(
            "disable-model-invocation: true",
            (output / "pi" / "skills" / "beta" / "SKILL.md").read_text(
                encoding="utf-8"
            ),
        )
        self.assertFalse(
            (
                output
                / "pi"
                / "skills"
                / "alpha"
                / "agents"
                / "openai.yaml"
            ).exists()
        )
        self.assertTrue(
            (
                output
                / "codex"
                / "skills"
                / "beta"
                / "agents"
                / "openai.yaml"
            ).is_file()
        )
        self.assertEqual(
            (self.repo / "skills" / "beta" / "SKILL.md").read_text(
                encoding="utf-8"
            ).count("disable-model-invocation:"),
            1,
        )

    def test_apply_links_and_removes_stale_outputs(self) -> None:
        self.run_tool("apply", "test")
        output = self.repo / "out"

        self.assert_symlink(
            self.home / ".pi" / "agent" / "APPEND_SYSTEM.md",
            output / "pi" / "APPEND_SYSTEM.md",
        )
        self.assert_symlink(
            self.home / ".pi" / "agent" / "skills" / "alpha",
            output / "pi" / "skills" / "alpha",
        )
        self.assert_symlink(
            self.home / ".codex" / "skills" / "beta",
            output / "codex" / "skills" / "beta",
        )

        self.run_tool("apply", "test")
        self.assert_symlink(
            self.home / ".pi" / "agent" / "skills" / "alpha",
            output / "pi" / "skills" / "alpha",
        )

        local_skill = (
            self.home
            / ".pi"
            / "agent"
            / "skills"
            / "local"
            / "SKILL.md"
        )
        local_skill.parent.mkdir(parents=True)
        local_skill.write_text("local\n", encoding="utf-8")

        self.write_profile(
            "base",
            """\
            [skills]
            beta = { auto_invoke = false }
            """,
        )
        self.write_host(
            "test",
            """\
            [pi]
            profiles = ["base"]
            instructions = ["second.md"]

            [codex]
            profiles = ["base"]
            """,
        )
        self.run_tool("apply", "test")

        self.assertFalse(
            os.path.lexists(self.home / ".pi" / "agent" / "skills" / "alpha")
        )
        self.assertTrue(local_skill.is_file())
        self.assert_symlink(
            self.home / ".pi" / "agent" / "APPEND_SYSTEM.md",
            output / "pi" / "APPEND_SYSTEM.md",
        )
        self.assertEqual(
            (output / "pi" / "APPEND_SYSTEM.md").read_text(encoding="utf-8"),
            "Second\n",
        )

        self.write_host(
            "test",
            """\
            [pi]
            profiles = ["base"]

            [codex]
            profiles = ["base"]
            """,
        )
        self.run_tool("apply", "test")
        self.assertFalse(
            os.path.lexists(self.home / ".pi" / "agent" / "APPEND_SYSTEM.md")
        )
        self.assertFalse((output / "pi" / "APPEND_SYSTEM.md").exists())

    def test_apply_replaces_managed_skills_directory_symlink(self) -> None:
        old_skills = self.repo / "out" / "pi" / "skills"
        old_skills.mkdir(parents=True)
        home_skills = self.home / ".pi" / "agent" / "skills"
        home_skills.parent.mkdir(parents=True)
        home_skills.symlink_to(old_skills, target_is_directory=True)

        self.run_tool("apply", "test")

        self.assertFalse(home_skills.is_symlink())
        self.assertTrue(home_skills.is_dir())
        self.assert_symlink(
            home_skills / "alpha",
            self.repo / "out" / "pi" / "skills" / "alpha",
        )

    def test_apply_conflict_does_not_replace_output(self) -> None:
        self.run_tool("apply", "test")
        output = self.repo / "out"

        self.write_profile(
            "base",
            """\
            [skills]
            alpha = {}
            beta = { auto_invoke = false }
            gamma = {}
            """,
        )
        self.write_host(
            "test",
            """\
            [pi]
            profiles = ["base"]
            instructions = ["first.md"]

            [codex]
            profiles = ["base"]
            """,
        )
        local_gamma = self.home / ".pi" / "agent" / "skills" / "gamma"
        local_gamma.mkdir()
        (local_gamma / "SKILL.md").write_text("local\n", encoding="utf-8")

        result = self.run_tool("apply", "test", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("path already exists", result.stderr)
        self.assertFalse((output / "pi" / "skills" / "gamma").exists())
        self.assertTrue((local_gamma / "SKILL.md").is_file())
        self.assertEqual(
            (output / "pi" / "APPEND_SYSTEM.md").read_text(encoding="utf-8"),
            "First\n\nSecond\n",
        )

    def test_diff_tracks_repository_and_generated_changes(self) -> None:
        result = self.run_tool("diff", "test")
        self.assertIn("out/ does not exist", result.stdout)
        self.assertIn("alpha", result.stdout)
        self.assertNotIn("No differences.", result.stdout)

        self.run_tool("apply", "test")
        result = self.run_tool("diff", "test")
        self.assertIn(
            "Comparing deployed out/ with target state for host test.",
            result.stdout,
        )
        self.assertIn("No differences.", result.stdout)

        self.write(
            "skills/alpha/SKILL.md",
            """\
            ---
            name: alpha
            ---
            # Alpha

            Updated.
            """,
        )
        result = self.run_tool("diff", "test")
        self.assertEqual(result.returncode, 0)
        self.assertIn("out/pi/skills/alpha/SKILL.md", result.stdout)
        self.assertIn("target/pi/skills/alpha/SKILL.md", result.stdout)
        self.assertIn("+Updated.", result.stdout)

        self.run_tool("apply", "test")
        self.write_profile(
            "base",
            """\
            [skills]
            alpha = {}
            beta = { auto_invoke = true }
            """,
        )
        result = self.run_tool("diff", "test")
        self.assertEqual(result.returncode, 0)
        self.assertIn("out/pi/skills/beta/SKILL.md", result.stdout)
        self.assertIn(
            "codex/skills/beta/agents/openai.yaml",
            result.stdout,
        )


if __name__ == "__main__":
    unittest.main()
