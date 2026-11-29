---
group: 0
kind: 15
id: "0x55278F54"
---
## EVENT_ANIMAL_DETECTED_THREAT

| | |
|---|---|
| Id | `0x55278F54` |
| Group | 0 |
| Kind (xboxsx-930) | 15 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_DETECTED_THREAT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 14 [EVENT_ANIMAL_DETECTED_PREDATOR](EVENT_ANIMAL_DETECTED_PREDATOR.md), kind 16 [EVENT_ANIMAL_DETECTED_TRAIN](EVENT_ANIMAL_DETECTED_TRAIN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
