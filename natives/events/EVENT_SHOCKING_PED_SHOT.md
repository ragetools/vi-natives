---
group: 0
kind: 201
id: "0x1E2F0411"
---
## EVENT_SHOCKING_PED_SHOT

| | |
|---|---|
| Id | `0x1E2F0411` |
| Group | 0 |
| Kind (xboxsx-930) | 201 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_SHOT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 200 [EVENT_SHOCKING_PED_SCREAMED](EVENT_SHOCKING_PED_SCREAMED.md), kind 202 [EVENT_SHOCKING_PED_TIED_BY_BOLAS](EVENT_SHOCKING_PED_TIED_BY_BOLAS.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
