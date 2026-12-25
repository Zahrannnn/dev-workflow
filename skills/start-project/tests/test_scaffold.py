"""Offline tests for scaffold.py using local temporary Git fixtures."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCAFFOLD = Path(__file__).resolve().parents[1] / "scripts" / "scaffold.py"


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True)


def write(root, rel, content):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode("utf-8"))


def commit(root):
    git(root, "add", "-A")
    git(root, "commit", "-qm", "fixture")


class ScaffoldTestCase(unittest.TestCase):
    def make_source(self):
        root = Path(self.tmp.name) / "source"
        subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True,
                       capture_output=True, text=True)
        git(root, "config", "core.autocrlf", "false")
        git(root, "config", "user.email", "test@example.com")
        git(root, "config", "user.name", "Test")
        write(root, "vite-starter/AGENTS.md", "ui rules\n")
        write(root, "vite-starter/package.json", "{}\n")
        write(root, "vite-starter/.editorconfig", "root = true\n")
        write(root, "vite-starter/src/app.tsx", "export default 1\n")
        write(root, "nestjs-starter/AGENTS.md", "api rules\n")
        write(root, "nestjs-starter/package.json", "{}\n")
        write(root, "profiles/vite/base/AGENTS.md", "lite ui rules\n")
        write(root, "profiles/vite/base/SHARED.md", "base vite\n")
        write(root, "profiles/vite/standard/AGENTS.md", "standard ui rules\n")
        write(root, "profiles/vite/standard/SHARED.md", "standard vite\n")
        write(root, "profiles/vite/standard/STANDARD.md", "standard only\n")
        write(root, "profiles/vite/include.json", json.dumps([".editorconfig"]))
        write(root, "profiles/nestjs/base/AGENTS.md", "lite api rules\n")
        write(root, "profiles/nestjs/base/SHARED.md", "base nest\n")
        write(root, "profiles/nestjs/standard/SHARED.md", "standard nest\n")
        commit(root)
        return root

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.source = self.make_source()

    def run_scaffold(self, dest, *extra, cwd=None):
        return subprocess.run(
            [sys.executable, str(SCAFFOLD), str(dest), "--source", str(self.source),
             *extra], capture_output=True, text=True, cwd=cwd)

    def dest(self, name="out"):
        return Path(self.tmp.name) / name


class CompositionTests(ScaffoldTestCase):
    def test_default_full_is_backward_compatible(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "AGENTS.md").is_file())
        self.assertTrue((dest / "package.json").is_file())
        self.assertTrue((dest / "src" / "app.tsx").is_file())
        self.assertFalse((dest / "SHARED.md").exists())
        self.assertFalse((dest / "client").exists())
        self.assertEqual(proc.stdout.count("profile=full"), 1)
        self.assertRegex(proc.stdout, r"at [0-9a-f]{40}")

    def test_lite_contains_only_includes_and_base(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "lite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        # base files, including AGENTS.md, are present
        self.assertEqual((dest / "AGENTS.md").read_text(encoding="utf-8"),
                         "lite ui rules\n")
        self.assertEqual((dest / "SHARED.md").read_text(encoding="utf-8"), "base vite\n")
        # include.json entries are copied from the full starter
        self.assertTrue((dest / ".editorconfig").is_file())
        # unlisted Full-only starter files are absent
        self.assertFalse((dest / "package.json").exists())
        self.assertFalse((dest / "src").exists())
        self.assertFalse((dest / "STANDARD.md").exists())
        self.assertEqual(proc.stdout.count("profile=lite"), 1)

    def test_standard_merges_base_then_overrides_it(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "standard")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual((dest / "SHARED.md").read_text(encoding="utf-8"),
                         "standard vite\n")
        self.assertEqual((dest / "AGENTS.md").read_text(encoding="utf-8"),
                         "standard ui rules\n")
        self.assertEqual((dest / "STANDARD.md").read_text(encoding="utf-8"),
                         "standard only\n")
        self.assertFalse((dest / "package.json").exists())

    def test_manifest_is_optional(self):
        os.remove(self.source / "profiles" / "vite" / "include.json")
        commit(self.source)
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "lite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "SHARED.md").is_file())
        self.assertFalse((dest / ".editorconfig").exists())

    def test_pair_composition_uses_client_server(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--api", "nestjs",
                                 "--profile", "standard")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual((dest / "client" / "AGENTS.md").read_text(encoding="utf-8"),
                         "standard ui rules\n")
        self.assertTrue((dest / "client" / "STANDARD.md").is_file())
        self.assertEqual((dest / "server" / "SHARED.md").read_text(encoding="utf-8"),
                         "standard nest\n")
        self.assertTrue((dest / "server" / "AGENTS.md").is_file())
        self.assertFalse((dest / "vite").exists())

    def test_full_pair_copies_both_starters(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--api", "nestjs")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "client" / "package.json").is_file())
        self.assertTrue((dest / "server" / "package.json").is_file())

    def test_split_writes_two_independent_repos(self):
        dest = self.dest("proj")
        proc = self.run_scaffold(dest, "--ui", "vite", "--api", "nestjs", "--split")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        front, back = dest / "proj-frontend", dest / "proj-backend"
        # Each layer lands at its repo root, with its own .git; the parent stays repo-less.
        self.assertTrue((front / "package.json").is_file())
        self.assertTrue((back / "package.json").is_file())
        self.assertFalse((front / "client").exists())
        self.assertFalse((back / "server").exists())
        self.assertFalse((dest / ".git").exists())
        for repo in (front, back):
            self.assertTrue((repo / ".git").is_dir())
            self.assertEqual(git(repo, "branch", "--show-current").stdout.strip(), "main")
            self.assertEqual(git(repo, "remote").stdout.strip(), "")
        # Both repos report the same pinned source revision.
        self.assertIn("proj-frontend", proc.stdout)
        self.assertIn("proj-backend", proc.stdout)
        shas = re.findall(r"at ([0-9a-f]{40}) to", proc.stdout)
        self.assertEqual(len(shas), 2)
        self.assertEqual(shas[0], shas[1])

    def test_split_profile_content_matches_single_layer(self):
        dest = self.dest("proj")
        proc = self.run_scaffold(dest, "--ui", "vite", "--api", "nestjs",
                                 "--profile", "lite", "--split")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        front = dest / "proj-frontend"
        self.assertEqual((front / "AGENTS.md").read_text(encoding="utf-8"),
                         "lite ui rules\n")
        self.assertTrue((front / "SHARED.md").is_file())
        self.assertFalse((front / "STANDARD.md").exists())
        self.assertEqual((front / ".editorconfig").read_text(encoding="utf-8"),
                         "root = true\n")

    def test_split_requires_both_layers(self):
        dest = self.dest("proj")
        proc = self.run_scaffold(dest, "--ui", "vite", "--split")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("--split needs both", proc.stderr)
        self.assertFalse(dest.exists())

    def test_split_refuses_nonempty_destination(self):
        dest = self.dest("proj")
        dest.mkdir()
        (dest / "keep.txt").write_text("x", encoding="utf-8")
        proc = self.run_scaffold(dest, "--ui", "vite", "--api", "nestjs", "--split")
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("Destination must be new or empty", proc.stderr)

    def test_destination_is_fresh_main_without_remote(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / ".git").is_dir())
        self.assertEqual(git(dest, "branch", "--show-current").stdout.strip(), "main")
        self.assertEqual(git(dest, "remote").stdout.strip(), "")

    def test_ref_selects_alternate_branch(self):
        git(self.source, "checkout", "-q", "-b", "hotfix")
        write(self.source, "vite-starter/src/hotfix.md", "hot\n")
        commit(self.source)
        git(self.source, "checkout", "-q", "main")
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--ref", "hotfix")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "src" / "hotfix.md").is_file())

    def test_relative_source_resolves_against_cwd(self):
        dest = self.dest("rel-out")
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "lite",
                                 "--source", "source", cwd=self.tmp.name)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        # the --source value overrode the default, so dest got the fixture profile
        self.assertTrue((dest / "SHARED.md").is_file())


class SafetyTests(ScaffoldTestCase):
    def test_rejects_escaping_include_path(self):
        write(self.source, "outside.txt", "secret\n")
        write(self.source, "profiles/vite/include.json",
              json.dumps(["../../outside.txt"]))
        commit(self.source)
        proc = self.run_scaffold(self.dest(), "--ui", "vite", "--profile", "lite")
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(self.dest().exists())

    def test_rejects_absolute_and_drive_include_paths(self):
        for bad in ("/etc/passwd", "C:/evil.txt"):
            write(self.source, "profiles/vite/include.json", json.dumps([bad]))
            commit(self.source)
            proc = self.run_scaffold(self.dest("d-" + re.sub(r"\W", "", bad)),
                                     "--ui", "vite", "--profile", "lite")
            self.assertNotEqual(proc.returncode, 0)

    def test_rejects_invalid_manifest(self):
        for bad in ("{not json", json.dumps({"file": "x"}), json.dumps(["a", "a"])):
            write(self.source, "profiles/vite/include.json", bad)
            commit(self.source)
            proc = self.run_scaffold(self.dest(), "--ui", "vite", "--profile", "lite")
            self.assertNotEqual(proc.returncode, 0)
            self.assertFalse(self.dest().exists())

    def test_rejects_missing_include_file(self):
        write(self.source, "profiles/vite/include.json", json.dumps(["nope.md"]))
        commit(self.source)
        proc = self.run_scaffold(self.dest(), "--ui", "vite", "--profile", "lite")
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(self.dest().exists())

    def test_rejects_missing_profile_directory(self):
        import shutil
        shutil.rmtree(self.source / "profiles")
        commit(self.source)
        proc = self.run_scaffold(self.dest(), "--ui", "vite", "--profile", "lite")
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(self.dest().exists())

    def test_rejects_file_directory_collision_between_layers(self):
        write(self.source, "profiles/vite/base/COLLIDE", "file in base\n")
        write(self.source, "profiles/vite/standard/COLLIDE/inner.txt", "dir in standard\n")
        commit(self.source)
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "standard")
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(dest.exists())

    def test_rejects_symlink_in_profiles(self):
        sys.path.insert(0, str(SCAFFOLD.parent))
        import scaffold
        sandbox = Path(self.tmp.name) / "sandbox"
        (sandbox / "profiles").mkdir(parents=True)
        write(sandbox, "profiles/real.md", "data\n")
        try:
            os.symlink(sandbox / "profiles" / "real.md", sandbox / "profiles" / "LINK.md")
        except OSError:
            self.skipTest("symlinks unavailable on this platform")
        with self.assertRaises(SystemExit):
            scaffold.clean_tree(argparse.ArgumentParser(), sandbox)

    def test_rejects_nonempty_destination(self):
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        proc = self.run_scaffold(dest, "--ui", "vite")
        self.assertNotEqual(proc.returncode, 0)

    def test_rejects_destination_inside_git_repo(self):
        outer = Path(self.tmp.name) / "outer"
        subprocess.run(["git", "init", "-q", "-b", "main", str(outer)], check=True,
                       capture_output=True, text=True)
        proc = self.run_scaffold(outer / "sub", "--ui", "vite")
        self.assertNotEqual(proc.returncode, 0)

    def test_accepts_preexisting_empty_destination(self):
        dest = self.dest()
        dest.mkdir(parents=True)
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "lite")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertTrue((dest / "AGENTS.md").is_file())

    def test_include_parent_directory_collides_with_base_file(self):
        write(self.source, "profiles/vite/base/a", "file in base\n")
        write(self.source, "vite-starter/a/b.txt", "included\n")
        write(self.source, "profiles/vite/include.json", json.dumps(["a/b.txt"]))
        commit(self.source)
        dest = self.dest()
        proc = self.run_scaffold(dest, "--ui", "vite", "--profile", "lite")
        self.assertNotEqual(proc.returncode, 0)
        self.assertFalse(dest.exists())
        self.assertIn("Collision", proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)

    def test_default_source_is_github_url(self):
        sys.path.insert(0, str(SCAFFOLD.parent))
        import scaffold
        from unittest import mock
        calls = []

        def fake_git(root, *args):
            calls.append(args)
            return "0" * 40

        original = scaffold.git
        scaffold.git = fake_git
        try:
            dest = self.dest("urlcheck")
            with mock.patch.object(sys, "argv",
                                   ["scaffold.py", str(dest), "--ui", "vite"]):
                with self.assertRaises(SystemExit):
                    scaffold.main()
        finally:
            scaffold.git = original
        clone_args = calls[0]
        self.assertIn("clone", clone_args)
        self.assertIn(scaffold.SOURCE, clone_args)
        self.assertEqual(scaffold.SOURCE,
                         "https://github.com/Zahrannnn/starter-packages.git")


if __name__ == "__main__":
    unittest.main()
