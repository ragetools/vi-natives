import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import natives_md
from natives_json import FIELDS, PARAM_FIELDS, RE_HASH, RE_NAMED, RE_NAMESPACE, RE_PARAM, RE_UNNAMED, entries, load


def check_native(sHash, tNative):
    tErrors = []
    if (not RE_HASH.fullmatch(sHash)):
        tErrors.append("hash must be 0x followed by 16 uppercase hex digits")
    if (not isinstance(tNative, dict)):
        return tErrors + ["a native must be an object"]
    tUnknown = set(tNative) - set(FIELDS)
    if (tUnknown):
        tErrors.append(f"unknown keys {sorted(tUnknown)}")
    tMissing = [s for s in FIELDS if s != "research" and s not in tNative]
    if (tMissing):
        return tErrors + [f"missing keys {tMissing}"]

    sName = tNative["name"]
    if (not isinstance(sName, str)):
        return tErrors + ["name must be a string"]
    if (RE_UNNAMED.fullmatch(sName)):
        if (sName != "_" + sHash):
            tErrors.append(f"unnamed native must be called _{sHash}")
    elif (not RE_NAMED.fullmatch(sName)):
        tErrors.append(f"name '{sName}' must be UPPER_SNAKE_CASE (with a leading _ for community names)")
    tAliases = tNative["aliases"]
    if (not isinstance(tAliases, list) or not all(isinstance(s, str) for s in tAliases)):
        tErrors.append("aliases must be an array of strings")
    elif (sName in tAliases or len(set(tAliases)) != len(tAliases)):
        tErrors.append("aliases must be unique and must not contain the current name")
    if (not isinstance(tNative["confidence"], str) or not tNative["confidence"]):
        tErrors.append("confidence must be a non-empty string")
    for sKey in ("return_type", "description", "return_description", "examples"):
        if (not isinstance(tNative[sKey], str)):
            return tErrors + [f"{sKey} must be a string"]
    if (not tNative["return_type"]):
        tErrors.append("return_type must not be empty")
    if (tNative["return_type"] == "void" and tNative["return_description"]):
        tErrors.append("return_description on a void native")
    if ("research" in tNative and not isinstance(tNative["research"], dict)):
        tErrors.append("research must be an object")

    tParams = tNative["params"]
    if (not isinstance(tParams, list)):
        return tErrors + ["params must be an array"]
    for i, tParam in enumerate(tParams):
        if (not isinstance(tParam, dict) or set(tParam) != set(PARAM_FIELDS) or not all(isinstance(v, str) for v in tParam.values())):
            tErrors.append(f"parameter {i} must hold exactly the strings {list(PARAM_FIELDS)}")
        elif (not tParam["type"] or not RE_PARAM.fullmatch(tParam["name"])):
            tErrors.append(f"parameter {i} needs a type and a name that is an identifier")
    tNames = [p.get("name") for p in tParams if isinstance(p, dict)]
    if (len(set(tNames)) != len(tNames)):
        tErrors.append("parameter names must be unique")
    return tErrors


def check_tree(tNatives):
    if (not isinstance(tNatives, dict) or not all(isinstance(t, dict) for t in tNatives.values())):
        return [("", "natives.json must map namespaces to objects of natives keyed by hash")], {}, {}
    tErrors = [(sNs, "namespace must be UPPER_SNAKE_CASE") for sNs in tNatives if not RE_NAMESPACE.fullmatch(sNs)]
    tByHash, tByName, tValid = {}, {}, []
    for sNs, sHash, tNative in entries(tNatives):
        sWhere = f"{sNs}/{sHash}"
        tNativeErrors = check_native(sHash, tNative)
        tErrors += [(sWhere, s) for s in tNativeErrors]
        if (sHash in tByHash):
            tErrors.append((sWhere, f"hash is already documented in {tByHash[sHash][0]}"))
        tByHash.setdefault(sHash, (sWhere, tNative))
        if (isinstance(tNative, dict) and isinstance(tNative.get("name"), str)):
            if (tNative["name"] in tByName):
                tErrors.append((sWhere, f"name {tNative['name']} is already used by {tByName[tNative['name']]}"))
            tByName.setdefault(tNative["name"], sWhere)
        if (not tNativeErrors):
            tValid.append((sWhere, tNative))
    for sWhere, tNative in tValid:
        for sAlias in tNative["aliases"]:
            if (sAlias in tByName):
                tErrors.append((sWhere, f"alias {sAlias} is the current name of {tByName[sAlias]}"))
    return tErrors, {sHash: t for sHash, (_, t) in tByHash.items()}, tByName


def check_base(sBase, oFile, tByHash, tByName):
    sTop = subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True).stdout.strip()
    sPath = Path(os.path.relpath(oFile.resolve(), sTop)).as_posix()
    sDir = sPath if oFile.is_dir() else os.path.dirname(sPath)
    show = lambda s: subprocess.run(["git", "-C", sTop, "show", f"{sBase}:{s}"], capture_output=True, text=True, encoding="utf-8")
    # The base holds the natives as one natives.json, or as one <NAMESPACE>/<Name>.md file per native.
    oJson = show(f"{sDir}/natives.json")
    if (oJson.returncode == 0):
        tOldNatives = json.loads(oJson.stdout)
    else:
        sList = subprocess.run(["git", "-C", sTop, "ls-tree", "-r", "--name-only", sBase, "--", sDir], capture_output=True, text=True, encoding="utf-8").stdout
        tPaths = [s for s in sList.splitlines() if s.endswith(".md") and s.count("/") == sDir.count("/") + 2]
        if (not tPaths):
            return []
        # One git process reads every file: `<sha> blob <size>\n<bytes>\n` per path.
        bBlob = subprocess.run(["git", "-C", sTop, "cat-file", "--batch"], input="".join(f"{sBase}:{s}\n" for s in tPaths).encode("utf-8"),
                               capture_output=True).stdout
        tTexts, iAt = {}, 0
        for s in tPaths:
            iEol = bBlob.index(b"\n", iAt)
            iSize = int(bBlob[iAt:iEol].split()[2])
            tTexts[s[len(sDir) + 1:]] = bBlob[iEol + 1:iEol + 1 + iSize].decode("utf-8")
            iAt = iEol + 1 + iSize + 1
        tOldNatives, _ = natives_md.load_texts(tTexts)
    tErrors = []
    for sNs, sHash, tOld in entries(tOldNatives):
        tNew = tByHash.get(sHash)
        if (not isinstance(tNew, dict) or not isinstance(tNew.get("aliases"), list)):
            if (tNew is None):
                tErrors.append((f"{sNs}/{sHash}", f"{tOld['name']} was removed; natives are renamed, never deleted"))
        elif (tNew["name"] != tOld["name"] and tOld["name"] not in tNew["aliases"] and tOld["name"] not in tByName):
            # An old name another native now carries cannot be an alias: that is a swap, and it passes.
            tErrors.append((f"{sNs}/{sHash}", f"renamed from {tOld['name']}: add \"{tOld['name']}\" to aliases"))
    return tErrors


def main():
    oParser = argparse.ArgumentParser(description="Validate the natives: the natives/ folder of <NAMESPACE>/<Name>.md files, or a natives.json.")
    oParser.add_argument("file", type=Path)
    oParser.add_argument("--base", help="git ref to compare against, to check renames and removals")
    oArgs = oParser.parse_args()

    tReadErrors = []
    if (oArgs.file.is_dir()):
        tNatives, tReadErrors = natives_md.load_dir(oArgs.file)
    else:
        try:
            tNatives = load(oArgs.file)
        except ValueError as oError:
            sys.exit(f"{oArgs.file}: not valid JSON: {oError}")
    tErrors, tByHash, tByName = check_tree(tNatives)
    tErrors = tReadErrors + tErrors
    if (oArgs.base):
        tErrors += check_base(oArgs.base, oArgs.file, tByHash, tByName)

    bActions = os.environ.get("GITHUB_ACTIONS") == "true"
    sFile = Path(os.path.relpath(oArgs.file)).as_posix()
    for sWhere, sError in tErrors:
        print(f"::error file={sFile}::{sWhere}: {sError}" if bActions else f"{sFile}: {sWhere}: {sError}")
    print(f"{len(tByHash)} natives checked, {len(tErrors)} errors")
    sys.exit(1 if tErrors else 0)


if __name__ == "__main__":
    main()
