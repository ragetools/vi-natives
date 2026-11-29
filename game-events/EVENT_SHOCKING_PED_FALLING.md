---
group: 0
kind: 168
id: "0x7D1C3621"
---
## EVENT_SHOCKING_PED_FALLING

| | |
|---|---|
| Id | `0x7D1C3621` |
| Group | 0 |
| Kind (xboxsx-930) | 168 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_FALLING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 167 [EVENT_SHOCKING_PED_ENTERED_COVER](EVENT_SHOCKING_PED_ENTERED_COVER.md), kind 169 [EVENT_SHOCKING_PED_JUMP](EVENT_SHOCKING_PED_JUMP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
