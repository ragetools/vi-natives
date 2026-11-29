import argparse
import os
import subprocess
import sys
from pathlib import Path

from natives_md import RE_NAMED, RE_PARAM_BULLET, RE_UNNAMED, file_name, load_tree, parse_text


def check_doc(tDoc):
    tErrors = []
    oPath = tDoc["path"]
    if (tDoc.get("ns") and tDoc["ns"] != oPath.parent.name):
        tErrors.append(f"ns '{tDoc['ns']}' does not match folder '{oPath.parent.name}'")

    sName = tDoc.get("name")
    if (sName is None):
        return tErrors
    if (RE_UNNAMED.fullmatch(sName)):
        if (tDoc.get("hash") and sName != "_" + tDoc["hash"]):
            tErrors.append(f"unnamed native must be called _{tDoc['hash']}")
    elif (not RE_NAMED.fullmatch(sName)):
        tErrors.append(f"name '{sName}' must be UPPER_SNAKE_CASE (with a leading _ for community names)")
    if (file_name(sName) != oPath.name):
        tErrors.append(f"file must be named {file_name(sName)}")
    if (sName in tDoc["aliases"]):
        tErrors.append("aliases must not contain the current name")

    if ("params" not in tDoc):
        return tErrors
    tNames = [sParam for _, sParam in tDoc["params"]]
    if (len(set(tNames)) != len(tNames)):
        tErrors.append("parameter names must be unique")
    tSections = tDoc["sections"]
    if (tNames and "Parameters" not in tSections):
        tErrors.append("missing '## Parameters' section")
    if (not tNames and "Parameters" in tSections):
        tErrors.append("'## Parameters' section on a native without parameters")
    if ("Parameters" in tSections):
        tBullets = [oMatch["name"] for oMatch in map(RE_PARAM_BULLET.match, tSections["Parameters"]) if oMatch]
        if (tBullets != tNames):
            tErrors.append(f"'## Parameters' lists {tBullets} but the signature has {tNames}")
    if (tDoc["ret"] == "void" and "Return value" in tSections):
        tErrors.append("'## Return value' section on a void native")
    return tErrors


def check_tree(tDocs):
    tErrors = []
    tByHash = {}
    tByName = {}
    for tDoc, _ in tDocs:
        if (tDoc.get("hash")):
            tByHash.setdefault(tDoc["hash"], []).append(tDoc)
        if (tDoc.get("name")):
            tByName.setdefault(tDoc["name"], []).append(tDoc)
    for sHash, tSame in tByHash.items():
        for tDoc in tSame[1:]:
            tErrors.append((tDoc["path"], f"hash {sHash} is already documented in {tSame[0]['path'].as_posix()}"))
    for sName, tSame in tByName.items():
        for tDoc in tSame[1:]:
            tErrors.append((tDoc["path"], f"name {sName} is already used by {tSame[0]['path'].as_posix()}"))
    for tDoc, _ in tDocs:
        for sAlias in tDoc["aliases"]:
            for tOther in tByName.get(sAlias, []):
                tErrors.append((tDoc["path"], f"alias {sAlias} is the current name of {tOther['path'].as_posix()}"))
    return tErrors, {sHash: tSame[0] for sHash, tSame in tByHash.items()}


def git(*tArgs):
    return subprocess.run(["git", *tArgs], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def check_base(sBase, oRoot, tByHash):
    tErrors = []
    sTop = git("rev-parse", "--show-toplevel").strip()
    sDiff = git("-C", sTop, "diff", "--name-status", "--no-renames", f"{sBase}...HEAD", "--", str(oRoot.resolve()))
    for sLine in sDiff.splitlines():
        sStatus, sPath = sLine.split("\t", 1)
        if (sStatus not in ("D", "M") or not sPath.endswith(".md")):
            continue
        tOld, _ = parse_text(git("-C", sTop, "show", f"{sBase}:{sPath}"))
        if (not tOld.get("hash") or not tOld.get("name")):
            continue
        tNew = tByHash.get(tOld["hash"])
        if (tNew is None):
            tErrors.append((Path(sTop) / sPath, f"{tOld['name']} ({tOld['hash']}) was removed; natives are renamed, never deleted"))
        elif (tNew["name"] != tOld["name"] and tOld["name"] not in tNew["aliases"]):
            tErrors.append((tNew["path"], f"renamed from {tOld['name']}: add \"{tOld['name']}\" to aliases"))
    return tErrors


def main():
    oParser = argparse.ArgumentParser(description="Validate native documentation files.")
    oParser.add_argument("root", type=Path)
    oParser.add_argument("--base", help="git ref to compare against, to check renames and removals")
    oArgs = oParser.parse_args()

    tDocs = load_tree(oArgs.root)
    tErrors = [(tDoc["path"], sError) for tDoc, tParseErrors in tDocs for sError in tParseErrors + check_doc(tDoc)]
    tTreeErrors, tByHash = check_tree(tDocs)
    tErrors += tTreeErrors
    if (oArgs.base):
        tErrors += check_base(oArgs.base, oArgs.root, tByHash)

    bActions = os.environ.get("GITHUB_ACTIONS") == "true"
    for oPath, sError in tErrors:
        sPath = Path(os.path.relpath(oPath)).as_posix()
        print(f"::error file={sPath}::{sError}" if bActions else f"{sPath}: {sError}")
    print(f"{len(tDocs)} natives checked, {len(tErrors)} errors")
    sys.exit(1 if tErrors else 0)


if __name__ == "__main__":
    main()
