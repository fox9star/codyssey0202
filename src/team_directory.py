"""Team directory inspector for GitFlow Trio profiles."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True)
class TeamMemberProfile:
    """Represents a parsed team member markdown file."""

    filename: str
    display_name: str
    git_author: str
    role: str


def parse_profile(file_path: Path) -> TeamMemberProfile:
    """Parse key metadata fields from a team profile markdown file."""
    lines = file_path.read_text(encoding="utf-8").splitlines()
    display_name = lines[0].lstrip("# ").strip() if lines else file_path.stem
    git_author = ""
    role = ""

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- **Git Author**:"):
            git_author = stripped.split(":", 1)[1].strip().strip("`")
        elif stripped.startswith("- **역할**:"):
            role = stripped.split(":", 1)[1].strip()

    return TeamMemberProfile(
        filename=file_path.name,
        display_name=display_name,
        git_author=git_author,
        role=role,
    )


def load_team_profiles(team_dir: Path) -> list[TeamMemberProfile]:
    """Load all member markdown profiles from the team directory."""
    if not team_dir.is_dir():
        raise FileNotFoundError(f"Team directory not found: {team_dir}")

    profiles: list[TeamMemberProfile] = []
    for path in sorted(team_dir.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        profiles.append(parse_profile(path))
    return profiles


def validate_profiles(profiles: list[TeamMemberProfile]) -> list[str]:
    """Return validation error messages for incomplete team profiles."""
    errors: list[str] = []
    if not profiles:
        errors.append("No team member markdown files found.")
        return errors

    for profile in profiles:
        if not profile.git_author:
            errors.append(f"{profile.filename}: missing 'Git Author' field")
        if not profile.role:
            errors.append(f"{profile.filename}: missing '역할' field")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect and validate team profiles.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail with non-zero exit code if any team profile is incomplete.",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    profiles = load_team_profiles(repo_root / "team")
    for profile in profiles:
        print(f"- {profile.display_name} ({profile.filename}): {profile.role}")

    if args.check:
        errors = validate_profiles(profiles)
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(f"Validation passed: {len(profiles)} team profiles verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
