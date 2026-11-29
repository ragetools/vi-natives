---
group: 0
kind: 14
id: "0x5C1D9E3A"
---
## EVENT_ANIMAL_DETECTED_PREDATOR

| | |
|---|---|
| Id | `0x5C1D9E3A` |
| Group | 0 |
| Kind (xboxsx-930) | 14 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_DETECTED_PREDATOR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 13 [EVENT_ANIMAL_DETECTED_PREY](EVENT_ANIMAL_DETECTED_PREY.md), kind 15 [EVENT_ANIMAL_DETECTED_THREAT](EVENT_ANIMAL_DETECTED_THREAT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
