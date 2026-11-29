import json
import re
from pathlib import Path

RE_HASH = re.compile(r"0x[0-9A-F]{16}")
RE_UNNAMED = re.compile(r"_0x[0-9A-F]{16}")
RE_NAMED = re.compile(r"_?[A-Z0-9]+(?:_[A-Z0-9]+)*")
RE_NAMESPACE = re.compile(r"_?[A-Z0-9]+(?:_[A-Z0-9]+)*")
RE_PARAM = re.compile(r"[A-Za-z_]\w*")
FIELDS = ("name", "aliases", "confidence", "return_type", "params", "description", "return_description", "examples", "research")
PARAM_FIELDS = ("type", "name", "description")
TWO_CELLS = {"Entity", "Ped", "Vehicle", "Object", "Vector3"}


def load(oPath):
    return json.loads(Path(oPath).read_text(encoding="utf-8"))


def save(oPath, tNatives):
    tSorted = {sNs: dict(sorted(tGroup.items())) for sNs, tGroup in sorted(tNatives.items()) if tGroup}
    tSorted = {sNs: {sHash: {sKey: tNative[sKey] for sKey in FIELDS if sKey in tNative} for sHash, tNative in tGroup.items()}
               for sNs, tGroup in tSorted.items()}
    Path(oPath).write_text(json.dumps(tSorted, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def entries(tNatives):
    """(namespace, hash, native) for every native."""
    return [(sNs, sHash, tNative) for sNs, tGroup in tNatives.items() for sHash, tNative in tGroup.items()]


def cells(sType):
    return 2 if sType in TWO_CELLS else 1
