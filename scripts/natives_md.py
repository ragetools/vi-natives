"""Reads and writes natives/<NAMESPACE>/<Name>.md: one Markdown file per native.

    ---
    ns: ENTITY
    aliases: ["_OLD_NAME"]
    confidence: verified-medium
    ---
    ## GET_ENTITY_COORDS

    ```c
    // 0x6C660BB25792A0F9
    Vector3 GET_ENTITY_COORDS(Entity entity, BOOL alive);
    ```

    Description, free text.

    ## Parameters
    * **entity**: The entity to read.

    ## Return value
    ## Examples
    ## Research
    ```json
    {...}
    ```
"""
import json
import re
from pathlib import Path

RE_UNNAMED = re.compile(r"_0x[0-9A-F]{16}")
RE_SIGNATURE = re.compile(r"(?P<ret>\S.*?)\s+(?P<name>\w+)\((?P<args>.*)\);")
RE_ARG = re.compile(r"(?P<type>\S.*?)\s*(?P<name>[A-Za-z_]\w*)")
RE_BULLET = re.compile(r"\* \*\*(?P<name>\w+)\*\*:(?P<text>.*)")
SECTIONS = {"Parameters": "params", "Return value": "return_description", "Examples": "examples", "Research": "research"}


def file_name(sName):
    if (RE_UNNAMED.fullmatch(sName)):
        return f"N_0x{sName[3:].lower()}.md"
    sPrefix = "_" if sName.startswith("_") else ""
    return sPrefix + "".join(s.capitalize() for s in sName.strip("_").split("_") if s) + ".md"


def render(sNs, sHash, t):
    tOut = ["---", f"ns: {sNs}"] + ([f"aliases: {json.dumps(t['aliases'])}"] if t["aliases"] else []) + [f"confidence: {t['confidence']}", "---",
            f"## {t['name']}", "", "```c", f"// {sHash}",
            f"{t['return_type']} {t['name']}({', '.join(p['type'] + ' ' + p['name'] for p in t['params'])});", "```"]
    if (t["description"]):
        tOut += ["", t["description"]]
    if (t["params"]):
        tOut += ["", "## Parameters"] + [f"* **{p['name']}**:" + (" " + p["description"] if p["description"] else "") for p in t["params"]]
    if (t["return_type"] != "void" or t["return_description"]):
        tOut += ["", "## Return value"] + ([t["return_description"]] if t["return_description"] else [])
    if (t["examples"]):
        tOut += ["", "## Examples", t["examples"]]
    if ("research" in t):
        tOut += ["", "## Research", "```json", json.dumps(t["research"], indent=1, ensure_ascii=False), "```"]
    return "\n".join(tOut) + "\n"


def parse(sText):
    """(namespace, hash, native, errors) of one file's text."""
    tLines = sText.replace("\r\n", "\n").split("\n")
    if (not tLines or tLines[0] != "---" or "---" not in tLines[1:]):
        return None, None, None, ["missing front matter"]
    tErrors = []
    iEnd = tLines.index("---", 1)
    tFront = {}
    for sLine in tLines[1:iEnd]:
        sKey, _, sValue = sLine.partition(":")
        tFront[sKey.strip()] = sValue.strip()
    for sKey in set(tFront) - {"ns", "aliases", "confidence"}:
        tErrors.append(f"unknown front matter key '{sKey}'")
    try:
        tAliases = json.loads(tFront.get("aliases", "[]"))
    except ValueError:
        tAliases = None
    if (not isinstance(tAliases, list) or not all(isinstance(s, str) for s in tAliases)):
        tErrors.append("aliases must be a JSON array of strings")
        tAliases = []

    tBody = tLines[iEnd + 1:]
    if (len(tBody) < 6 or not tBody[0].startswith("## ") or tBody[1] != "" or tBody[2] != "```c" or tBody[5] != "```"):
        return tFront.get("ns"), None, None, tErrors + ["expected '## NAME', a blank line, then a ```c block holding the hash comment and the signature"]
    sName = tBody[0][3:].strip()
    sHash = tBody[3][3:].strip() if tBody[3].startswith("// ") else ""
    oSig = RE_SIGNATURE.fullmatch(tBody[4].strip())
    if (not oSig):
        return tFront.get("ns"), sHash, None, tErrors + [f"cannot read the signature '{tBody[4]}'"]
    if (oSig["name"] != sName):
        tErrors.append(f"the signature names '{oSig['name']}' but the heading names '{sName}'")
    tParams = []
    for sArg in (oSig["args"].split(",") if oSig["args"].strip() else []):
        oArg = RE_ARG.fullmatch(sArg.strip())
        if (oArg):
            tParams.append({"type": oArg["type"], "name": oArg["name"], "description": ""})
        else:
            tErrors.append(f"cannot read the parameter '{sArg.strip()}'")
    t = {"name": sName, "aliases": tAliases, "confidence": tFront.get("confidence", ""), "return_type": oSig["ret"], "params": tParams,
         "description": "", "return_description": "", "examples": ""}

    tText, tSections, sPart, bFence = [], {}, None, False
    for sLine in tBody[6:]:
        if (sLine.startswith("```")):
            bFence = not bFence
        elif (not bFence and sLine.startswith("## ")):
            sPart = SECTIONS.get(sLine[3:])
            if (sPart is None):
                tErrors.append(f"unknown section '{sLine}' (use ### inside a description)")
            elif (sPart in tSections):
                tErrors.append(f"'{sLine}' twice")
            tSections[sPart] = []
            continue
        (tSections[sPart] if sPart else tText).append(sLine)
    if (bFence):
        tErrors.append("unclosed code fence")
    t["description"] = "\n".join(tText).strip()
    t["return_description"] = "\n".join(tSections.get("return_description", [])).strip()
    t["examples"] = "\n".join(tSections.get("examples", [])).strip()
    tBullets = {}
    for sLine in tSections.get("params", []):
        oBullet = RE_BULLET.fullmatch(sLine)
        if (oBullet):
            tBullets[oBullet["name"]] = oBullet["text"].strip()
        elif (sLine.strip()):
            tErrors.append(f"'{sLine}' in Parameters is not a '* **name**: text' line")
    if (tParams and list(tBullets) != [p["name"] for p in tParams]):
        tErrors.append(f"'## Parameters' lists {list(tBullets)} but the signature has {[p['name'] for p in tParams]}")
    for p in tParams:
        p["description"] = tBullets.get(p["name"], "")
    if ("research" in tSections):
        sJson = "\n".join(tSections["research"]).strip()
        try:
            if (not (sJson.startswith("```json") and sJson.endswith("```"))):
                raise ValueError("it must be one ```json block")
            t["research"] = json.loads(sJson[len("```json"):-3])
        except ValueError as oError:
            tErrors.append(f"'## Research' is not valid: {oError}")
    return tFront.get("ns"), sHash, t, tErrors


def load_texts(tTexts):
    """({NS: {hash: native}}, [(path, error)]) of {"NAMESPACE/Name.md": text}."""
    tNatives, tErrors = {}, []
    for sPath, sText in sorted(tTexts.items()):
        sFolder = sPath.split("/")[0]
        sNs, sHash, t, tFileErrors = parse(sText)
        tErrors += [(sPath, s) for s in tFileErrors]
        if (t is None):
            continue
        if (sNs != sFolder):
            tErrors.append((sPath, f"ns '{sNs}' does not match folder '{sFolder}'"))
        if (file_name(t["name"]) != sPath.split("/")[-1]):
            tErrors.append((sPath, f"file must be named {file_name(t['name'])}"))
        tGroup = tNatives.setdefault(sFolder, {})
        if (sHash in tGroup):
            tErrors.append((sPath, f"hash {sHash} has another file in {sFolder}"))
        tGroup[sHash] = t
    return tNatives, tErrors


def native_files(oDir):
    return [oFile for oFile in oDir.glob("*/*.md") if oFile.parent.name.isupper()]


def load_dir(oDir):
    oDir = Path(oDir)
    return load_texts({oFile.relative_to(oDir).as_posix(): oFile.read_text(encoding="utf-8") for oFile in native_files(oDir)})


def save_dir(oDir, tNatives):
    oDir = Path(oDir)
    tWrites = {(sNs, file_name(t["name"])): render(sNs, sHash, t) for sNs, tGroup in tNatives.items() for sHash, t in tGroup.items()}
    for oFile in native_files(oDir):
        if ((oFile.parent.name, oFile.name) not in tWrites):
            oFile.unlink()
    for (sNs, sFile), sText in tWrites.items():
        oFile = oDir / sNs / sFile
        oFile.parent.mkdir(parents=True, exist_ok=True)
        if (not oFile.exists() or oFile.read_text(encoding="utf-8") != sText):
            oFile.write_text(sText, encoding="utf-8", newline="\n")
    for oFolder in oDir.iterdir():
        if (oFolder.is_dir() and not any(oFolder.iterdir())):
            oFolder.rmdir()
