import json
import sys
from pathlib import Path

from natives_md import file_name, load_tree

TYPES = {
    "int": "int",
    "uint": "unsigned int",
    "u64": "Any",
    "any": "Any",
    "unused": "Any",
    "bool": "BOOL",
    "float": "float",
    "entity": "Entity",
    "vector3": "Vector3",
    "out": "Any*",
}

CELLS = {"entity": 2, "vector3": 2}


def cell_count(tParams):
    return sum(CELLS.get(sType, 1) for sType in tParams)


def c_type(sType):
    if (sType is None):
        return "void"
    if (sType.startswith("cells")):
        return "Any"
    return TYPES[sType]


def render(sName, tNative):
    tArgs = [f"{c_type(sType)} p{i}" for i, sType in enumerate(tNative["params"])]
    sOut = "\n".join([
        "---",
        f"ns: {tNative['namespace']}",
        f"confidence: {tNative['confidence']}",
        "---",
        f"## {sName}",
        "",
        "```c",
        f"// {tNative['id']}",
        f"{c_type(tNative['ret'])} {sName}({', '.join(tArgs)});",
        "```",
    ]) + "\n"
    if (tNative["params"]):
        sOut += "\n## Parameters\n" + "".join(f"* **p{i}**: \n" for i in range(len(tNative["params"])))
    sRet = tNative["ret"]
    if (sRet is not None):
        sOut += "\n## Return value\n"
        if (sRet.startswith("cells")):
            sOut += f"\nReturns {sRet[5:]} cells.\n"
    return sOut


def differences(sName, tNative, tDoc):
    tOut = []
    if (tDoc.get("name") != sName and sName not in tDoc["aliases"]):
        tOut.append(f"named {tDoc.get('name')}, JSON says {sName}")
    iParams = len(tDoc.get("params", []))
    if (iParams != len(tNative["params"])):
        tOut.append(f"{iParams} parameters, JSON says {len(tNative['params'])}")
    if ((tDoc.get("ret") == "void") != (tNative["ret"] is None)):
        tOut.append(f"returns {tDoc.get('ret')}, JSON says {c_type(tNative['ret'])}")
    return tOut


def main():
    if (len(sys.argv) != 3):
        sys.exit("usage: build_natives.py <natives.json> <natives dir>")
    tNatives = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["natives"]
    oOut = Path(sys.argv[2])
    tByHash = {tDoc["hash"]: tDoc for tDoc, _ in load_tree(oOut) if tDoc.get("hash")}

    iCreated = 0
    for sName, tNative in sorted(tNatives.items()):
        if (cell_count(tNative["params"]) != tNative["args"]):
            print(f"warning: {sName} params use {cell_count(tNative['params'])} cells, args says {tNative['args']}")
        tDoc = tByHash.get(tNative["id"])
        if (tDoc):
            for sDiff in differences(sName, tNative, tDoc):
                print(f"differs: {tDoc['path'].as_posix()}: {sDiff}")
            continue
        oFile = oOut / tNative["namespace"] / file_name(sName)
        oFile.parent.mkdir(parents=True, exist_ok=True)
        oFile.write_text(render(sName, tNative), encoding="utf-8", newline="\n")
        iCreated += 1
    print(f"{iCreated} natives created, {len(tNatives) - iCreated} already documented")


if __name__ == "__main__":
    main()
