---
group: 0
kind: 17
id: "0x8D637C64"
---
## EVENT_ANIMAL_RESPONDED_TO_THREAT

| | |
|---|---|
| Id | `0x8D637C64` |
| Group | 0 |
| Kind (xboxsx-930) | 17 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_RESPONDED_TO_THREAT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 16 [EVENT_ANIMAL_DETECTED_TRAIN](EVENT_ANIMAL_DETECTED_TRAIN.md), kind 18 [EVENT_ANIMAL_TAMING_CALLOUT](EVENT_ANIMAL_TAMING_CALLOUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
