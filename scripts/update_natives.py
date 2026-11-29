"""Updates natives/ (one <NAMESPACE>/<Name>.md per native, or a natives.json) from rage.tools' natives list (openrage's assets/gta6_script_names/natives-gta6-merged.json).

    python scripts/update_natives.py <natives-gta6-merged.json> natives

The list's name wins, its estimate stands in for a name it lacks, and the old name goes to aliases. An estimate
never replaces a name checked against the game (verified-*, corroborated, inferred-high); a name another native
already takes is not used. A signature that does not fill the list's argument cells is reported. Each native's
`research` is the list's record: handler RVA, call count, cells, evidence, estimate.
"""
import sys

from natives_json import cells, entries, load, save

KEEP = ("verified-high", "verified-medium", "verified-descriptive", "verified-deny", "corroborated", "inferred-high")
RESEARCH = ("rva", "calls", "arg_cells", "return_cells", "evidence", "estimate", "estimate_confidence", "estimate_evidence",
            "scripthook_vi_guess", "scripthook_vi_confidence")


def main():
    if (len(sys.argv) != 3):
        sys.exit("usage: update_natives.py <natives-gta6-merged.json> <natives folder or natives.json>")
    tList = load(sys.argv[1])
    tEntries = {sHash: (sNs, tEntry) for sNs, tGroup in tList.items() if isinstance(tGroup, dict) for sHash, tEntry in tGroup.items()}
    tNatives = load(sys.argv[2])
    tAll = entries(tNatives)

    # Names are claimed in rank order: the list's names, then its estimates, then the names the natives already had.
    # An estimate another native already claims is not used; a kept name another native claims falls back to _0x<hash>.
    tClaimed = {t["name"]: h for _, h, t in tAll if h not in tEntries}
    tChoice = {}
    for sOldNs, sHash, tNative in tAll:
        sNs, tEntry = tEntries.get(sHash, (None, None))
        if (tEntry and tEntry["confidence"] != "unnamed"):
            tChoice[sHash] = (tEntry["name"], f"rage.tools {tEntry['confidence']}", sNs if sNs != "UNKNOWN" else sOldNs)
            tClaimed[tEntry["name"]] = sHash
    tEstimates = {}
    for _, sHash, tNative in tAll:
        tEntry = tEntries.get(sHash, (None, {}))[1]
        if (sHash in tEntries and sHash not in tChoice and "::" in tEntry.get("estimate", "") and tNative["confidence"] not in KEEP):
            tEstimates.setdefault(tEntry["estimate"].split("::", 1)[1], []).append(sHash)
    for sName, tSame in tEstimates.items():
        if (len(tSame) == 1 and sName not in tClaimed):
            tEntry = tEntries[tSame[0]][1]
            tChoice[tSame[0]] = (sName, f"rage.tools estimate {tEntry.get('estimate_confidence', 'low')}", tEntry["estimate"].split("::", 1)[0])
            tClaimed[sName] = tSame[0]

    tPlans = []
    for sOldNs, sHash, tNative in tAll:
        if (sHash not in tEntries):
            continue
        sName, sConfidence, sNs = tChoice.get(sHash, (tNative["name"], tNative["confidence"], sOldNs))
        if (sHash not in tChoice):
            if (tClaimed.get(sName, sHash) != sHash):
                sName, sConfidence = "_" + sHash, "unnamed"
            tClaimed[sName] = sHash
        if (sName == tNative["name"] and tNative["confidence"] in KEEP):
            sConfidence = tNative["confidence"]
        tPlans.append((sOldNs, sHash, tNative, sName, sConfidence, sNs))

    tCurrent = {p[3] for p in tPlans} | {t["name"] for _, h, t in tAll if h not in tEntries}
    iRenamed = iMoved = 0
    for sOldNs, sHash, tNative, sName, sConfidence, sNs in tPlans:
        tEntry = tEntries[sHash][1]
        tAliases = tNative["aliases"] + ([tNative["name"]] if sName != tNative["name"] else [])
        tNative["aliases"] = [s for i, s in enumerate(tAliases) if s != sName and s not in tCurrent and s not in tAliases[:i]]
        iRenamed += sName != tNative["name"]
        tNative["name"], tNative["confidence"] = sName, sConfidence
        tNative["research"] = {sKey: tEntry[sKey] for sKey in RESEARCH if sKey in tEntry}
        if (sum(cells(p["type"]) for p in tNative["params"]) != tEntry["arg_cells"]
                or (tNative["return_type"] == "void") != (tEntry["return_cells"] == 0)):
            print(f"warning: {sName}: signature does not fill {tEntry['arg_cells']} argument cells, returning {tEntry['return_cells']}")
        if (sNs != sOldNs):
            del tNatives[sOldNs][sHash]
            tNatives.setdefault(sNs, {})[sHash] = tNative
            iMoved += 1
    save(sys.argv[2], tNatives)
    print(f"{len(tPlans)} natives updated, {iRenamed} renamed, {iMoved} moved, {len(tAll) - len(tPlans)} not in the list left as they are")


if __name__ == "__main__":
    main()
