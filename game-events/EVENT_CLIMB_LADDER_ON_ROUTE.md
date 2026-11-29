---
group: 0
kind: 25
id: "0x0ADCEADB"
---
## EVENT_CLIMB_LADDER_ON_ROUTE

| | |
|---|---|
| Id | `0x0ADCEADB` |
| Group | 0 |
| Kind (xboxsx-930) | 25 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CLIMB_LADDER_ON_ROUTE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 24 [_0xD6704AEB](_0xD6704AEB.md), kind 26 [EVENT_CLIMB_NAVMESH_ON_ROUTE](EVENT_CLIMB_NAVMESH_ON_ROUTE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
