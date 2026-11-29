---
group: 0
kind: 228
id: "0x87289455"
---
## EVENT_SHOCKING_SEEN_PED_ROBBED

| | |
|---|---|
| Id | `0x87289455` |
| Group | 0 |
| Kind (xboxsx-930) | 228 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_PED_ROBBED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 227 [EVENT_SHOCKING_SEEN_PED_LOOTED](EVENT_SHOCKING_SEEN_PED_LOOTED.md), kind 229 [EVENT_SHOCKING_SEEN_PED_INTIMIDATED](EVENT_SHOCKING_SEEN_PED_INTIMIDATED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
