"""Builds natives/events/<Event>.md and natives/events/README.md from natives/events/latest.json, which points at the
newest b<N>.json.

    python scripts/build_events.py

An event id is the joaat of its name, so ids and names carry over from build to build; kinds, groups and data sizes
belong to one build. For a new build, add natives/events/b<N>.json, point latest.json at it, then run this script.
"""
import json
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "natives" / "events"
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


def render_index(tEvents, sBuild):
    iNamed = sum(1 for t in tEvents if t["name"])
    tLines = ["# Game events", "",
              f"One page per event the game posts for scripts, the GTA VI counterpart of GTA V's `gameEventTriggered`. "
              f"Build {sBuild}; the data is in [latest.json](latest.json).", "",
              "- An event id is the joaat hash of its name (case-insensitive), the same in every build.",
              "- Group 0 lists every event of the engine table; groups 1 to 8 list only the events seen while the game ran.",
              "- Names marked ≈ were matched from two words and a few may be coincidences; `_0x…` pages have no name yet.",
              "- Scripts read an event with `GET_EVENT_DATA(group, index, buffer, size)`.", "",
              f"{iNamed} of {len(tEvents)} events are named.", "",
              "| Group | Kind | Id | Event | Seen | Data size |", "|---|---|---|---|---|---|"]
    for t in tEvents:
        sMark = " ≈" if t["name_match"] == "two words" else ""
        sKind = "" if t["kind"] is None else str(t["kind"])
        tLines.append(f"| {t['group']} | {sKind} | `{t['id']}` | {link(t)}{sMark} | {'yes' if t['seen'] else ''} | "
                      f"{t['data_size'] or ''} |")
    return "\n".join(tLines) + "\n"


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
