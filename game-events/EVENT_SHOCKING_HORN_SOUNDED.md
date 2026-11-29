---
group: 0
kind: 176
id: "0x55FF7343"
---
## EVENT_SHOCKING_HORN_SOUNDED

| | |
|---|---|
| Id | `0x55FF7343` |
| Group | 0 |
| Kind (xboxsx-930) | 176 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_HORN_SOUNDED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 175 [EVENT_SHOCKING_HIJACKING](EVENT_SHOCKING_HIJACKING.md), kind 177 [EVENT_SHOCKING_HORSE_REARED](EVENT_SHOCKING_HORSE_REARED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
