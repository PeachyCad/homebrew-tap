"""Render the formula only from a published release of the CLI."""
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

repo = os.environ.get("CLI_REPO","PeachyCad/openui-index")
if not re.fullmatch(r"[\w.-]+/openui-index",repo):
    raise SystemExit("Unexpected repository")
release = json.loads(subprocess.check_output(["gh","api",f"repos/{repo}/releases/latest"]))
tag = release["tag_name"]
if not re.fullmatch(r"v\d+\.\d+\.\d+",tag) or release["draft"] or release["prerelease"]:
    raise SystemExit("Expected a stable vX.Y.Z release")
version = tag[1:]
name = f"openui-index-{version}.tar.gz"
asset = next(a for a in release["assets"] if a["name"]==name)
with tempfile.TemporaryDirectory() as directory:
    subprocess.run(["gh","release","download",tag,"--repo",repo,"--pattern",name,"--dir",directory],check=True)
    digest = hashlib.sha256((Path(directory)/name).read_bytes()).hexdigest()
if asset.get("digest") != f"sha256:{digest}":
    raise SystemExit("Missing or inconsistent release asset digest")
template = Path("openui-index.rb.in").read_text()
content = template.replace("@REPO@",repo).replace("@VERSION@",version).replace("@DIGEST@",digest)
Path("Formula").mkdir(exist_ok=True)
Path("Formula/openui-index.rb").write_text(content)
