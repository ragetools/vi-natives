---
group: 0
kind: 90
id: "0xD7092502"
---
## EVENT_PICKUP_CARRIABLE

| | |
|---|---|
| Id | `0xD7092502` |
| Group | 0 |
| Kind (xboxsx-930) | 90 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PICKUP_CARRIABLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 89 [EVENT_PERSCHAR_PED_SPAWNED](EVENT_PERSCHAR_PED_SPAWNED.md), kind 91 [EVENT_PLACE_CARRIABLE_ONTO_PARENT](EVENT_PLACE_CARRIABLE_ONTO_PARENT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
