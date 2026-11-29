---
group: 0
kind: 27
id: "0x18AC17CE"
---
## EVENT_COMBAT_TAUNT

| | |
|---|---|
| Id | `0x18AC17CE` |
| Group | 0 |
| Kind (xboxsx-930) | 27 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_COMBAT_TAUNT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 26 [EVENT_CLIMB_NAVMESH_ON_ROUTE](EVENT_CLIMB_NAVMESH_ON_ROUTE.md), kind 28 [EVENT_COMMUNICATE_EVENT](EVENT_COMMUNICATE_EVENT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
