import json
import re
from pathlib import Path

RE_UNNAMED = re.compile(r"_0x[0-9A-F]{16}")
RE_NAMED = re.compile(r"_?[A-Z0-9]+(?:_[A-Z0-9]+)*")
RE_HASH = re.compile(r"0x[0-9A-F]{16}")
RE_SIGNATURE = re.compile(r"(?P<ret>\S.*?)\s+(?P<name>\w+)\((?P<args>.*)\);")
RE_ARG = re.compile(r"(?:cs_type\([^)]*\)\s*)?(?P<type>\S.*?)\s*(?P<name>[A-Za-z_]\w*)")
RE_PARAM_BULLET = re.compile(r"\* \*\*(?P<name>\w+)\*\*:")
SECTIONS = ("Parameters", "Return value", "Examples")


def file_name(sName):
    if (RE_UNNAMED.fullmatch(sName)):
        return f"N_0x{sName[3:].lower()}.md"
    sPrefix = "_" if sName.startswith("_") else ""
    sPascal = "".join(sPart.capitalize() for sPart in sName.strip("_").split("_") if sPart)
    return f"{sPrefix}{sPascal}.md"


def parse_text(sText):
    tErrors = []
    tDoc = {"aliases": []}
    tLines = sText.replace("\r\n", "\n").split("\n")

    if (not tLines or tLines[0] != "---" or "---" not in tLines[1:]):
        return tDoc, ["missing front matter"]
    iEnd = tLines.index("---", 1)
    for sLine in tLines[1:iEnd]:
        sKey, _, sValue = sLine.partition(":")
        sKey, sValue = sKey.strip(), sValue.strip()
        if (sKey == "aliases"):
            try:
                tDoc["aliases"] = json.loads(sValue)
            except ValueError:
                tErrors.append("aliases is not a JSON array")
                continue
            if (not isinstance(tDoc["aliases"], list) or not all(isinstance(s, str) for s in tDoc["aliases"])):
                tErrors.append("aliases must be a JSON array of strings")
                tDoc["aliases"] = []
        elif (sKey in ("ns", "confidence")):
            tDoc[sKey] = sValue
        else:
            tErrors.append(f"unknown front matter key '{sKey}'")
    for sKey in ("ns", "confidence"):
        if (not tDoc.get(sKey)):
            tErrors.append(f"front matter needs '{sKey}'")

    tBody = tLines[iEnd + 1:]
    if (len(tBody) < 5 or not tBody[0].startswith("## ") or tBody[1] != "" or tBody[2] != "```c"):
        return tDoc, tErrors + ["expected '## NAME', a blank line, then a ```c block right after the front matter"]
    tDoc["name"] = tBody[0][3:]
    sComment, sSignature = tBody[3], tBody[4]
    if (len(tBody) < 6 or tBody[5] != "```"):
        tErrors.append("the ```c block must hold exactly the hash comment and the signature")

    tHashes = sComment[3:].split() if sComment.startswith("// ") else []
    if (not tHashes or not RE_HASH.fullmatch(tHashes[0])):
        tErrors.append("first line of the ```c block must be '// 0x<16 uppercase hex digits>'")
    else:
        tDoc["hash"] = tHashes[0]

    oSignature = RE_SIGNATURE.fullmatch(sSignature)
    if (not oSignature):
        return tDoc, tErrors + [f"cannot parse signature '{sSignature}'"]
    tDoc["ret"] = oSignature["ret"]
    tDoc["params"] = []
    sArgs = oSignature["args"].strip()
    for sArg in (sArgs.split(",") if sArgs else []):
        oArg = RE_ARG.fullmatch(sArg.strip())
        if (not oArg):
            tErrors.append(f"cannot parse parameter '{sArg.strip()}'")
            continue
        tDoc["params"].append((oArg["type"], oArg["name"]))
    if (oSignature["name"] != tDoc["name"]):
        tErrors.append(f"signature names '{oSignature['name']}' but the heading names '{tDoc['name']}'")

    tDoc["sections"] = {}
    sSection = None
    bFence = False
    for sLine in tBody[6:]:
        if (sLine.startswith("```")):
            bFence = not bFence
            continue
        if (bFence):
            continue
        if (sLine.startswith("## ")):
            sSection = sLine[3:]
            if (sSection not in SECTIONS):
                tErrors.append(f"unknown section '## {sSection}' (use ### inside descriptions)")
            elif (sSection in tDoc["sections"]):
                tErrors.append(f"duplicate section '## {sSection}'")
            tDoc["sections"].setdefault(sSection, [])
            continue
        if (sSection):
            tDoc["sections"][sSection].append(sLine)
    if (bFence):
        tErrors.append("unclosed code fence")
    return tDoc, tErrors


def parse(oPath):
    tDoc, tErrors = parse_text(oPath.read_text(encoding="utf-8"))
    tDoc["path"] = oPath
    return tDoc, tErrors


def load_tree(oRoot):
    return [parse(oPath) for oPath in sorted(Path(oRoot).glob("*/*.md"))]
