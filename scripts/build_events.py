"""Builds game-events/<Event>.md and game-events/README.md from game-events/latest.json, which points at the newest
b<N>.json.

    python scripts/build_events.py

An event id is the joaat of its name, so ids and names carry over from build to build; kinds, groups and data sizes
belong to one build. For a new build, add game-events/b<N>.json, point latest.json at it, then run this script.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "game-events"
UNNAMED_COLUMNS = 6
MATCH = {
    "phrase": "matched as a whole phrase (a native name, a parser enum value name or a dictionary word)",
    "word": "matched as `EVENT_` plus one word",
    "two words": "matched as `EVENT_` plus two words; a few such matches may be coincidences",
}


def load_latest():
    oLatest = DIR / "latest.json"
    sText = oLatest.read_text(encoding="utf-8").strip()
    if (not sText.startswith("{")):
        sText = (DIR / sText).read_text(encoding="utf-8")
    return json.loads(sText)


def title(tEvent):
    return tEvent["name"] or f"_{tEvent['id']}"


def link(tEvent):
    return f"[{title(tEvent)}]({title(tEvent)}.md)"


def render(tEvent, tByKind, sBuild):
    tLines = ["---", f"group: {tEvent['group']}"]
    if (tEvent["kind"] is not None):
        tLines.append(f"kind: {tEvent['kind']}")
    tLines += [f"id: \"{tEvent['id']}\"", "---", f"## {title(tEvent)}", "", "| | |", "|---|---|",
               f"| Id | `{tEvent['id']}` |", f"| Group | {tEvent['group']} |"]
    if (tEvent["kind"] is not None):
        tLines.append(f"| Kind ({sBuild}) | {tEvent['kind']} |")
    tLines.append(f"| Seen while the game ran | {'yes' if tEvent['seen'] else 'no'} |")
    iSize = tEvent["data_size"]
    tLines += [f"| Data size | {f'{iSize} bytes' if iSize else 'unknown'} |", ""]
    if (tEvent["name"]):
        tLines.append(f"The id is `joaat(\"{tEvent['name']}\")`: the name was {MATCH[tEvent['name_match']]}.")
        if (tEvent["same_hash"]):
            tLines.append("Other strings with the same hash: " + ", ".join(f"`{s}`" for s in tEvent["same_hash"]) + ".")
    else:
        tLines.append("Name not found yet: the id is the joaat of a name nobody has matched.")
    tLines.append("")
    if (tEvent["kind"] is not None):
        tNear = [f"kind {i} {link(tByKind[i])}" for i in (tEvent["kind"] - 1, tEvent["kind"] + 1) if i in tByKind]
        tLines += ["Neighbours in the engine table: " + ", ".join(tNear) + ".", ""]
    sSize = f", `size` up to {iSize}" if iSize else ""
    tLines += ["## Reading it", "",
               f"A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`{sSize}."]
    return "\n".join(tLines) + "\n"


def family(tEvent, tCounts):
    tParts = tEvent["name"].split("_")
    sFamily = tParts[1] if (len(tParts) > 2) else "OTHER"
    return sFamily if (tCounts.get(sFamily, 0) >= 3) else "OTHER"


def seen_mark(tEvent):
    return "✓ " if tEvent["seen"] else ""


def render_index(tEvents, sBuild):
    tNamed = [t for t in tEvents if t["name"]]
    tUnnamed = [t for t in tEvents if not t["name"] and t["group"] == 0]
    tOther = [t for t in tEvents if not t["name"] and t["group"] != 0]
    tCounts = defaultdict(int)
    for t in tNamed:
        tParts = t["name"].split("_")
        tCounts[tParts[1] if (len(tParts) > 2) else "OTHER"] += 1
    tFamilies = defaultdict(list)
    for t in tNamed:
        tFamilies[family(t, tCounts)].append(t)
    tOrder = sorted(s for s in tFamilies if s != "OTHER") + (["OTHER"] if "OTHER" in tFamilies else [])
    iSeen = sum(1 for t in tEvents if t["seen"])
    tJump = [f"[{s}](#{s.lower()}) {len(tFamilies[s])}" for s in tOrder]
    tJump.append(f"[unnamed](#unnamed) {len(tUnnamed)}")
    if (tOther):
        tJump.append(f"[other groups](#other-groups) {len(tOther)}")
    tLines = ["# Game events", "",
              f"**{len(tEvents)} events · {len(tNamed)} named · {iSeen} seen live** · build {sBuild} · "
              f"data in [latest.json](latest.json)", "",
              "What the game posts for scripts, GTA V's `gameEventTriggered`. An id is the joaat of the event name; a script "
              "reads an event with `GET_EVENT_DATA(group, index, buffer, size)`. Every event links to its page.", "",
              "✓ seen while the game ran · ≈ name matched from two words, may be a coincidence · Data: most bytes "
              "`GET_EVENT_DATA` copies", "",
              " · ".join(tJump), ""]
    for sFamily in tOrder:
        tLines += [f"## {sFamily}", "", "| Event | Id | Kind | Data |", "|---|---|---|---|"]
        for t in sorted(tFamilies[sFamily], key=lambda t: t["name"]):
            sMark = " ≈" if (t["name_match"] == "two words") else ""
            sKind = "" if (t["kind"] is None) else str(t["kind"])
            tLines.append(f"| {seen_mark(t)}{link(t)}{sMark} | `{t['id']}` | {sKind} | {t['data_size'] or ''} |")
        tLines.append("")
    tLines += ["## Unnamed", "", "Group 0 events whose name is not found yet: id, then kind.", "",
               "|" + " |" * UNNAMED_COLUMNS, "|" + "---|" * UNNAMED_COLUMNS]
    tCells = [f"{seen_mark(t)}[`{t['id']}`](_{t['id']}.md) {t['kind']}" for t in sorted(tUnnamed, key=lambda t: t["kind"])]
    for i in range(0, len(tCells), UNNAMED_COLUMNS):
        tRow = tCells[i:i + UNNAMED_COLUMNS] + [""] * (UNNAMED_COLUMNS - len(tCells[i:i + UNNAMED_COLUMNS]))
        tLines.append("| " + " | ".join(tRow) + " |")
    tLines.append("")
    if (tOther):
        tLines += ["## Other groups", "", "Events of groups 1 to 8, listed when seen while the game ran.", "",
                   "| Group | Id | Data |", "|---|---|---|"]
        for t in sorted(tOther, key=lambda t: (t["group"], t["id"])):
            tLines.append(f"| {t['group']} | {seen_mark(t)}[`{t['id']}`](_{t['id']}.md) | {t['data_size'] or ''} |")
        tLines.append("")
    return "\n".join(tLines)


def main():
    tDoc = load_latest()
    tEvents = tDoc["events"]
    tByKind = {t["kind"]: t for t in tEvents if t["kind"] is not None and t["group"] == 0}
    tWrites = {f"{title(t)}.md": render(t, tByKind, tDoc["build"]) for t in tEvents}
    if (len(tWrites) != len(tEvents)):
        sys.exit("two events share a page name")
    tWrites["README.md"] = render_index(tEvents, tDoc["build"])
    for oFile in DIR.glob("*.md"):
        if (oFile.name not in tWrites):
            oFile.unlink()
    for sFile, sText in tWrites.items():
        oFile = DIR / sFile
        if (not oFile.exists() or oFile.read_text(encoding="utf-8") != sText):
            oFile.write_text(sText, encoding="utf-8", newline="\n")
    print(f"{len(tEvents)} events written to {DIR}")


if (__name__ == "__main__"):
    main()
