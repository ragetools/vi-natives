"""Builds structs/b<N>.json and enums/b<N>.json from a rage::par dump of the game's parser schema and a table of
recovered names, and points the structs/latest.json and enums/latest.json symlinks at them.

    python scripts/build_structs.py <par-tree.json> <names.tsv> xboxsx-930

<par-tree.json> is the JSON object the cfx.su rage::par page embeds (its xz blob, decompressed).
<names.tsv> holds `0xHHHHHHHH<TAB>name` rows; a row names a hash only when joaat(name) == hash,
spelled as is (this build hashes parser names case-kept).
The build's number after its last `-` names the files: xboxsx-930 writes b930.json.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RE_HASHED = re.compile(r"_0x([0-9A-Fa-f]{8})")
RE_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
RE_MEMBER = re.compile(r"\t(.*) (\S+);")
RE_VALUE = re.compile(r"\t(\S+) = (-?\d+),")


def joaat(sText):
    h = 0
    for c in sText.encode("utf-8"):
        h = (h + c) & 0xFFFFFFFF
        h = (h + (h << 10)) & 0xFFFFFFFF
        h ^= h >> 6
    h = (h + (h << 3)) & 0xFFFFFFFF
    h ^= h >> 11
    return (h + (h << 15)) & 0xFFFFFFFF


def hex32(h):
    return f"0x{h:08X}"


def load_names(oPath):
    tNames = {}
    for sLine in oPath.read_text(encoding="utf-8").splitlines():
        sKey, sName = (sLine.split("\t") + [""])[:2]
        if (re.fullmatch(r"0x[0-9A-Fa-f]{8}", sKey) and RE_IDENT.fullmatch(sName) and joaat(sName) == int(sKey, 16)):
            tNames[int(sKey, 16)] = sName
    return tNames


def main():
    if (len(sys.argv) != 4):
        sys.exit("usage: build_structs.py <par-tree.json> <names.tsv> <build>")
    sBuild = sys.argv[3]
    sFile = "b" + sBuild.rsplit("-", 1)[-1] + ".json"
    tTree = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    tNames = load_names(Path(sys.argv[2]))

    def named(sDump):
        oMatch = RE_HASHED.fullmatch(sDump)
        h = int(oMatch[1], 16) if oMatch else joaat(sDump)
        return hex32(h), (tNames.get(h) if oMatch else sDump)

    def ref(sDump):
        sHash, sName = named(sDump)
        return sName or sHash

    def clean_type(sType):
        sType = re.sub(r" /\*.*?\*/", "", sType)
        sType = re.sub(r"\$([^$]+)\$", r"\1", sType)
        return re.sub(r"@([^@]+)@", lambda m: ref(m[1]), sType)

    tStructs, tEnums = {}, {}

    def visit(tStruct, sParent):
        sHash, sName = named(tStruct["name"])
        tDeclared = {}
        for sLine in tStruct["markup"].splitlines():
            if (sLine.startswith("\t")):
                oMatch = RE_MEMBER.fullmatch(sLine)
                if (not oMatch):
                    sys.exit(f"{tStruct['name']}: member declared as {sLine!r}")
                tDeclared[oMatch[2]] = oMatch[1]
        tFields = []
        for tField in tStruct.get("fields", []):
            sFieldHash, sFieldName = named(tField["name"])
            tFields.append({
                "name": sFieldName,
                "hash": sFieldHash,
                "offset": tField["offset"],
                "size": tField["size"],
                "align": tField["align"],
                "type": clean_type(tDeclared[tField["name"]]),
                "kind": tField["type"],
                "subtype": tField["subtype"],
            })
        tStructs[sHash] = {
            "name": sName,
            "size": tStruct.get("size", 0),
            "align": tStruct.get("align", 0),
            "base": ref(sParent) if sParent else None,
            "fields": tFields,
        }
        for tChild in tStruct.get("children", []):
            visit(tChild, tStruct["name"])

    for tStruct in tTree["structs"]:
        visit(tStruct, None)
    for tEnum in tTree["enums"]:
        sHash, sName = named(tEnum["name"])
        tValues = []
        for sLine in tEnum["markup"].splitlines():
            if (sLine.startswith("\t")):
                oMatch = RE_VALUE.fullmatch(sLine)
                if (not oMatch):
                    sys.exit(f"{tEnum['name']}: value declared as {sLine!r}")
                sValueHash, sValueName = named(oMatch[1])
                tValues.append({"name": sValueName, "hash": sValueHash, "value": int(oMatch[2])})
        tEnums[sHash] = {"name": sName, "values": tValues}

    # One struct, field or value per line keeps the file diffable without indenting every key.
    def block(tItems, sList):
        tOut = []
        for sHash, tItem in sorted(tItems.items()):
            sHead = json.dumps({k: v for k, v in tItem.items() if k != sList}, ensure_ascii=False)[:-1]
            sRows = ",\n".join("   " + json.dumps(t, ensure_ascii=False) for t in tItem[sList])
            tOut.append(f'  "{sHash}": {sHead}, "{sList}": [' + (f"\n{sRows}\n  ]}}" if sRows else "]}"))
        return "{\n" + ",\n".join(tOut) + "\n }"

    for sKind, tItems, sList in (("structs", tStructs, "fields"), ("enums", tEnums, "values")):
        oDir = ROOT / sKind
        oDir.mkdir(exist_ok=True)
        (oDir / sFile).write_text(f'{{\n "build": "{sBuild}",\n "{sKind}": {block(tItems, sList)}\n}}\n',
                                  encoding="utf-8", newline="\n")
        json.loads((oDir / sFile).read_text(encoding="utf-8"))
        oLink = oDir / "latest.json"
        oLink.unlink(missing_ok=True)
        try:
            oLink.symlink_to(sFile)
        except OSError:
            # Without symlink rights (Windows), git checks a link out as a file holding its target; writing the
            # target there keeps it a link in the commit.
            oLink.write_text(sFile, encoding="utf-8", newline="")

    tFields = [f for t in tStructs.values() for f in t["fields"]]
    tValues = [v for t in tEnums.values() for v in t["values"]]
    print(f"structs {len(tStructs)}, named {sum(bool(t['name']) for t in tStructs.values())}")
    print(f"enums {len(tEnums)}, named {sum(bool(t['name']) for t in tEnums.values())}")
    print(f"fields {len(tFields)}, named {sum(bool(f['name']) for f in tFields)}")
    print(f"values {len(tValues)}, named {sum(bool(v['name']) for v in tValues)}")


if __name__ == "__main__":
    main()
