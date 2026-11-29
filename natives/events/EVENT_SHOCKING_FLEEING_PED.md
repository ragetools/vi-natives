---
group: 0
kind: 163
id: "0x49862A93"
---
## EVENT_SHOCKING_FLEEING_PED

| | |
|---|---|
| Id | `0x49862A93` |
| Group | 0 |
| Kind (xboxsx-930) | 163 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_FLEEING_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 162 [EVENT_SHOCKING_FISHING_CAST](EVENT_SHOCKING_FISHING_CAST.md), kind 164 [EVENT_SHOCKING_FLEEING_VEHICLE](EVENT_SHOCKING_FLEEING_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
