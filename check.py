"""Check the registry manifest and setup guides without calling any tools."""

import json
import re
import sys
from pathlib import Path

import jsonschema

try:
    import tomllib
except ImportError:
    import tomli as tomllib

root = Path(__file__).resolve().parent
manifest = json.loads((root / "server.json").read_text())
schema = json.loads(Path(sys.argv[1]).read_text())
assert manifest["$schema"] == schema["$id"]
jsonschema.validate(manifest, schema)
url = "https://api.antapi.dev/mcp"
assert manifest["remotes"] == [{"type": "streamable-http", "url": url}]
assert manifest["repository"]["url"] == "https://github.com/antapi-dev/antapi-mcp"


def check_guide(path):
    guide = (root / path).read_text()
    rows = re.findall(r"^\| `(\w+)` .* \| `([\w:]+)` \|$", guide, re.M)
    tools = dict(rows)
    assert len(rows) == len(tools) == 19, path
    assert len(set(re.findall(r"/tools/([\w-]+)", guide))) == 6, path
    cursor, vscode, arguments = [
        json.loads(block) for block in re.findall(r"```json\n(.*?)```", guide, re.S)
    ]
    assert cursor["mcpServers"]["antapi"]["url"] == url
    assert vscode["servers"]["antapi"] == {"type": "http", "url": url}
    assert arguments["input"]["domain"] and arguments["idempotency_key"]
    config = tomllib.loads(guide.split("```toml\n")[1].split("```")[0])
    assert config["mcp_servers"]["antapi"]["url"] == url
    return tools


assert check_guide("README.md") == check_guide("README.zh-CN.md")
print("Registry manifest, client examples and 19 tool scopes checked.")
