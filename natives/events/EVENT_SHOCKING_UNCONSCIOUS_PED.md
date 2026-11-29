---
group: 0
kind: 243
id: "0x08E59E4F"
---
## EVENT_SHOCKING_UNCONSCIOUS_PED

| | |
|---|---|
| Id | `0x08E59E4F` |
| Group | 0 |
| Kind (xboxsx-930) | 243 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_UNCONSCIOUS_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 242 [EVENT_SHOCKING_TRESPASSING](EVENT_SHOCKING_TRESPASSING.md), kind 244 [EVENT_SHOCKING_VISIBLE_REACTION](EVENT_SHOCKING_VISIBLE_REACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
