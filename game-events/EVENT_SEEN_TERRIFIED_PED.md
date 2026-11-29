---
group: 0
kind: 326
id: "0xBB1EEFDA"
---
## EVENT_SEEN_TERRIFIED_PED

| | |
|---|---|
| Id | `0xBB1EEFDA` |
| Group | 0 |
| Kind (xboxsx-930) | 326 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SEEN_TERRIFIED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 325 [EVENT_PRE_MELEE_KILL](EVENT_PRE_MELEE_KILL.md), kind 327 [EVENT_REVIVE_ENTITY](EVENT_REVIVE_ENTITY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
