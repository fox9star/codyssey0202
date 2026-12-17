"""Team directory inspector for GitFlow Trio profiles."""

from __future__ import annotations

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
    """Load all markdown profiles from the team directory."""
    return [parse_profile(path) for path in sorted(team_dir.glob("*.md"))]


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    profiles = load_team_profiles(repo_root / "team")
    for profile in profiles:
        print(f"- {profile.display_name} ({profile.filename}): {profile.role}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
