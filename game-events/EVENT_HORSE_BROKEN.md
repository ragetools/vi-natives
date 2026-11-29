---
group: 0
kind: 313
id: "0x0D078005"
---
## EVENT_HORSE_BROKEN

| | |
|---|---|
| Id | `0x0D078005` |
| Group | 0 |
| Kind (xboxsx-930) | 313 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HORSE_BROKEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 312 [EVENT_HORSE_STARTED_BREAKING](EVENT_HORSE_STARTED_BREAKING.md), kind 314 [EVENT_PICKUP_SPAWNED](EVENT_PICKUP_SPAWNED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
