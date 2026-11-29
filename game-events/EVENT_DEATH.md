---
group: 0
kind: 33
id: "0xAEEF7F93"
---
## EVENT_DEATH

| | |
|---|---|
| Id | `0xAEEF7F93` |
| Group | 0 |
| Kind (xboxsx-930) | 33 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DEATH")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 32 [EVENT_DAMAGE](EVENT_DAMAGE.md), kind 34 [EVENT_DRAFT_ANIMAL_DETACHED_FROM_VEHICLE](EVENT_DRAFT_ANIMAL_DETACHED_FROM_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
