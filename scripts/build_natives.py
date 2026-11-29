import json
import re
import sys
from pathlib import Path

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


def file_name(sName, sId):
    if (sName.startswith("_0x")):
        return f"N_0x{sId[2:].lower()}.md"
    sPrefix = "_" if sName.startswith("_") else ""
    sPascal = "".join(sPart.capitalize() for sPart in sName.strip("_").split("_") if sPart)
    return f"{sPrefix}{sPascal}.md"


def header(sName, tNative):
    tArgs = [f"{c_type(sType)} p{i}" for i, sType in enumerate(tNative["params"])]
    sLines = [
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
    ]
    return "\n".join(sLines) + "\n"


def body(tNative):
    sOut = ""
    if (tNative["params"]):
        sOut += "\n## Parameters\n" + "".join(f"* **p{i}**: \n" for i in range(len(tNative["params"])))
    sRet = tNative["ret"]
    if (sRet is not None):
        sOut += "\n## Return value\n"
        if (sRet.startswith("cells")):
            sOut += f"\nReturns {sRet[5:]} cells.\n"
    return sOut


def main():
    if (len(sys.argv) != 3):
        sys.exit("usage: build_natives.py <natives.json> <output dir>")
    tNatives = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["natives"]
    oOut = Path(sys.argv[2])
    iWritten = 0
    for sName, tNative in sorted(tNatives.items()):
        if (cell_count(tNative["params"]) != tNative["args"]):
            print(f"warning: {sName} params use {cell_count(tNative['params'])} cells, args says {tNative['args']}")
        oFile = oOut / tNative["namespace"] / file_name(sName, tNative["id"])
        sHeader = header(sName, tNative)
        if (oFile.exists()):
            sOld = oFile.read_text(encoding="utf-8")
            oMatch = re.match(r"(?s)---.*?\n```c\n.*?\n```\n", sOld)
            sRest = sOld[oMatch.end():] if oMatch else body(tNative)
        else:
            sRest = body(tNative)
        oFile.parent.mkdir(parents=True, exist_ok=True)
        oFile.write_text(sHeader + sRest, encoding="utf-8", newline="\n")
        iWritten += 1
    print(f"{iWritten} natives written to {oOut}")


if __name__ == "__main__":
    main()
