"""Export selected starter layers into an independent Git working tree."""
import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path, PurePosixPath

SOURCE = "https://github.com/Zahrannnn/starter-packages.git"
DATA_PROFILES = ("lite", "standard")


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def clean_tree(parser, root):
    """Reject symlinks and nested Git data inside a tree we copy from."""
    if not root.is_dir():
        parser.error(f"Missing directory {root}")
    for item in root.rglob("*"):
        if item.is_symlink():
            parser.error(f"Symlinks are not allowed: {item}")
        if item.name == ".git":
            parser.error(f"Nested Git data is not allowed: {item}")


def safe_relative(parser, raw):
    """Validate an exact manifest path; return it as a relative Path."""
    if not raw or "\\" in raw or raw.startswith("~") or re.match(r"^[A-Za-z]:", raw):
        parser.error(f"Unsafe include path: {raw!r}")
    pure = PurePosixPath(raw)
    if pure.is_absolute() or any(part in ("", ".", "..") for part in pure.parts):
        parser.error(f"Unsafe include path: {raw!r}")
    return Path(*pure.parts)


def read_includes(parser, profile_root, starter):
    """Read the optional include.json manifest: exact starter files, copied first."""
    manifest = profile_root / "include.json"
    if not manifest.is_file():
        return []
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        parser.error(f"Invalid profile manifest {manifest}")
    if not isinstance(data, list) or not all(isinstance(e, str) for e in data):
        parser.error(f"Invalid profile manifest {manifest}: must be a JSON array of strings")
    if len(set(data)) != len(data):
        parser.error(f"Invalid profile manifest {manifest}: duplicate entries")
    rels = [safe_relative(parser, entry) for entry in data]
    for rel in rels:
        src = starter / rel
        if not src.is_file():
            parser.error(f"Include is not a file in {starter.name}: {rel}")
    return rels


def tree_entries(root):
    """Return (file set, dir set) of a tree as relative paths."""
    files, dirs = set(), set()
    for item in root.rglob("*"):
        rel = item.relative_to(root)
        (files if item.is_file() else dirs).add(rel)
    return files, dirs


def check_collisions(parser, layers):
    """Fail on file/directory type conflicts across layers (before any copy)."""
    seen = {}
    for label, files, dirs in layers:
        for rel, kind in [(rel, "file") for rel in files] + [(rel, "dir") for rel in dirs]:
            prior = seen.get(rel)
            if prior and prior[0] != kind:
                parser.error(f"Collision in {label}: {rel} is a {prior[0]} elsewhere "
                             f"but a {kind} here")
            seen[rel] = (kind, label)


def assemble(parser, repo, stack, profile, target):
    """Stage one layer: full copies the whole starter; lite/standard are data-only."""
    starter = repo / (stack + "-starter")
    if not (starter / "AGENTS.md").is_file():
        parser.error(f"Unexpected starter layout in {stack}-starter")
    clean_tree(parser, starter)
    if profile not in DATA_PROFILES:
        shutil.copytree(starter, target)
        return
    profile_root = repo / "profiles" / stack
    base, std = profile_root / "base", profile_root / "standard"
    if not base.is_dir():
        parser.error(f"Missing profiles/{stack}/base in source")
    if profile == "standard" and not std.is_dir():
        parser.error(f"Missing profiles/{stack}/standard in source")
    clean_tree(parser, profile_root)
    includes = read_includes(parser, profile_root, starter)
    layers = [("base",) + tree_entries(base)]
    if profile == "standard":
        layers.append(("standard",) + tree_entries(std))
    include_files = set(includes)
    include_dirs = {parent for rel in includes for parent in rel.parents
                    if parent != Path(".")}
    check_collisions(parser, layers + [("include", include_files, include_dirs)])
    target.mkdir(parents=True)
    for rel in includes:
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(starter / rel, target / rel)
    shutil.copytree(base, target, dirs_exist_ok=True)
    if profile == "standard":
        shutil.copytree(std, target, dirs_exist_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--ui", choices=["vite", "next"])
    parser.add_argument("--api", choices=["nestjs", "dotnet"])
    parser.add_argument("--profile", choices=["full", *DATA_PROFILES], default="full")
    parser.add_argument("--source", default=None,
                        help="Optional local Git repo for offline testing")
    parser.add_argument("--ref", default="main")
    parser.add_argument("--split", action="store_true",
                        help="With both layers: write <dest>/<name>-frontend and "
                             "<dest>/<name>-backend as two independent Git repos "
                             "(deployed separately) instead of one repo with client/ and server/")
    args = parser.parse_args()
    layers = {key: value for key, value in
              (("client", args.ui), ("server", args.api)) if value}
    if not layers:
        parser.error("Select --ui and/or --api")
    if args.split and len(layers) != 2:
        parser.error("--split needs both --ui and --api")
    dest = args.destination.expanduser().resolve()
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        parser.error("Destination must be new or empty")
    if any((parent / ".git").exists() for parent in dest.parents):
        parser.error("Choose a location outside an existing Git project")
    source = SOURCE if args.source is None else str(Path(args.source).expanduser().resolve())

    with tempfile.TemporaryDirectory() as temp:
        repo = Path(temp) / "source"
        try:
            git(temp, "-c", "core.autocrlf=false", "clone", "--quiet", "--no-checkout",
                "--depth=1", "--branch", args.ref, "--", source, str(repo))
        except subprocess.CalledProcessError:
            parser.error(f"Could not clone {source} (ref {args.ref})")
        revision = git(repo, "rev-parse", "HEAD")
        paths = [name + "-starter" for name in layers.values()]
        if args.profile in DATA_PROFILES:
            try:
                git(repo, "-c", "core.autocrlf=false", "-c", "core.eol=lf", "restore",
                    "--source=HEAD", "--worktree", "--", "profiles")
            except subprocess.CalledProcessError:
                parser.error(f"profiles/ is missing in {source} at {args.ref}")
        # core.eol=lf pins the smudge: with text=auto attributes, core.autocrlf=false alone
        # still writes platform-native endings on checkout, so exports would differ by OS.
        git(repo, "-c", "core.autocrlf=false", "-c", "core.eol=lf", "restore",
            "--source=HEAD", "--worktree", "--", *paths)

        stage = Path(temp) / "stage"
        pair = len(layers) == 2
        for folder, name in layers.items():
            assemble(parser, repo, name, args.profile, stage / folder if pair else stage)

        if args.split:
            dest.mkdir(parents=True, exist_ok=True)
            if any(dest.iterdir()):
                parser.error("Destination must stay empty until the export is written")
            name = dest.name
            roots = {}
            for folder, suffix in (("client", "frontend"), ("server", "backend")):
                target = dest / f"{name}-{suffix}"
                shutil.copytree(stage / folder, target)
                git(target, "init", "-q", "-b", "main")
                roots[suffix] = target
            print(f"Exported {layers['client']} (profile={args.profile}) "
                  f"at {revision} to {roots['frontend']}")
            print(f"Exported {layers['server']} (profile={args.profile}) "
                  f"at {revision} to {roots['backend']}")
        else:
            dest.mkdir(parents=True, exist_ok=True)
            if any(dest.iterdir()):
                parser.error("Destination must stay empty until the export is written")
            shutil.copytree(stage, dest, dirs_exist_ok=True)
            git(dest, "init", "-q", "-b", "main")
            print(f"Exported {', '.join(layers.values())} (profile={args.profile}) "
                  f"at {revision} to {dest}")
        print("Next step: wf-setup")


if __name__ == "__main__":
    main()
