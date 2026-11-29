---
group: 0
kind: 16
id: "0x22107C24"
---
## EVENT_ANIMAL_DETECTED_TRAIN

| | |
|---|---|
| Id | `0x22107C24` |
| Group | 0 |
| Kind (xboxsx-930) | 16 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_DETECTED_TRAIN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 15 [EVENT_ANIMAL_DETECTED_THREAT](EVENT_ANIMAL_DETECTED_THREAT.md), kind 17 [EVENT_ANIMAL_RESPONDED_TO_THREAT](EVENT_ANIMAL_RESPONDED_TO_THREAT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
