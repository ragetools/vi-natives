---
group: 0
kind: 34
id: "0xDCE400E2"
---
## EVENT_DRAFT_ANIMAL_DETACHED_FROM_VEHICLE

| | |
|---|---|
| Id | `0xDCE400E2` |
| Group | 0 |
| Kind (xboxsx-930) | 34 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DRAFT_ANIMAL_DETACHED_FROM_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 33 [EVENT_DEATH](EVENT_DEATH.md), kind 35 [EVENT_DRAGGED_OUT_CAR](EVENT_DRAGGED_OUT_CAR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
