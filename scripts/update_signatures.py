"""Replaces placeholder signatures in natives/ with the typed ones of rage.tools' natives list.

    python scripts/update_signatures.py <natives-gta6-merged.json> natives

A native's signature is replaced only when every parameter is still a placeholder (p0, p1...) with no description,
no return description is written, and the list's parameters fill the native's argument cells and its return type
matches its return cells. Types come from the list; a parameter keeps its placeholder name unless the list gives it a
descriptive one. The types of list entries marked `types_source: modpapi` are modpapi/scripthook-vi's binary typing
(CC BY 4.0).
"""
import re
import sys

from natives_json import cells, entries, load, save

RE_PLACEHOLDER = re.compile(r"p\d+")
RE_GENERIC = re.compile(r"(any|ref|i|f|b|h|s|str|hash|vec|v|ped|veh|vehicle|ent|entity|obj|object|p|a|arg|param|unk)\d*")


def ident(sName, i):
    s = re.sub(r"\W", "_", sName or "").strip("_")
    return s if s and not s[0].isdigit() else f"p{i}"


def main():
    if (len(sys.argv) != 3):
        sys.exit("usage: update_signatures.py <natives-gta6-merged.json> <natives folder or natives.json>")
    tList = {h: e for g in load(sys.argv[1]).values() if isinstance(g, dict) for h, e in g.items()}
    tNatives = load(sys.argv[2])
    iTyped = iNamed = iSkipped = 0
    for _, sHash, tNative in entries(tNatives):
        tEntry = tList.get(sHash)
        if (not tEntry or "params" not in tEntry):
            continue
        if (any(not RE_PLACEHOLDER.fullmatch(p["name"]) or p["description"] for p in tNative["params"]) or tNative["return_description"]):
            iSkipped += 1
            continue
        tParams = tEntry["params"]
        sReturn = tEntry.get("return_type") or "void"
        if (sum(cells(p["type"]) for p in tParams) != tEntry["arg_cells"] or (sReturn == "void") != (tEntry["return_cells"] == 0)):
            iSkipped += 1
            continue
        tNew, tSeen = [], set()
        for i, p in enumerate(tParams):
            sName = ident(p.get("name"), i)
            if (tEntry.get("types_source") == "modpapi" or RE_GENERIC.fullmatch(sName.lower())):
                sName = f"p{i}"
            if (sName in tSeen):
                sName = f"{sName}{i}"
            tSeen.add(sName)
            iNamed += not RE_PLACEHOLDER.fullmatch(sName)
            tNew.append({"type": p["type"].strip() or "Any", "name": sName, "description": ""})
        if (tNew != tNative["params"] or sReturn != tNative["return_type"]):
            tNative["params"], tNative["return_type"] = tNew, sReturn
            iTyped += 1
    save(sys.argv[2], tNatives)
    print(f"{iTyped} signatures typed, {iNamed} parameters named, {iSkipped} left as they are")


if __name__ == "__main__":
    main()
