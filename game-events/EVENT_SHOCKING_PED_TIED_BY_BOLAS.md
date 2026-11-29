---
group: 0
kind: 202
id: "0xDD65ED41"
---
## EVENT_SHOCKING_PED_TIED_BY_BOLAS

| | |
|---|---|
| Id | `0xDD65ED41` |
| Group | 0 |
| Kind (xboxsx-930) | 202 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_TIED_BY_BOLAS")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 201 [EVENT_SHOCKING_PED_SHOT](EVENT_SHOCKING_PED_SHOT.md), kind 203 [EVENT_SHOCKING_PLANE_FLY_BY](EVENT_SHOCKING_PLANE_FLY_BY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
