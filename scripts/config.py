"""Write a config folder for `valxel repos`: the platform's config with our repos as its only
platform_repos. Usage: config.py <agentic-sdlc config dir> <repos.yaml> <out dir>; prints the repos."""
import shutil
import sys
from pathlib import Path

import yaml

platform, ours, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
repos = (yaml.safe_load(ours.read_text()) or {}).get("repos") or {}
assert repos and all(r.startswith("valxel-adoption/") for r in repos), "repos.yaml lists valxel-adoption repos only"
shutil.copytree(platform, out, dirs_exist_ok=True)
std = yaml.safe_load((out / "repos.yaml").read_text())
std["platform_repos"] = repos
(out / "repos.yaml").write_text(yaml.safe_dump(std, sort_keys=False))
print(" ".join(repos))
