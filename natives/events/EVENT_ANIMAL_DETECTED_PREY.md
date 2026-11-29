---
group: 0
kind: 13
id: "0xFDFCDD8C"
---
## EVENT_ANIMAL_DETECTED_PREY

| | |
|---|---|
| Id | `0xFDFCDD8C` |
| Group | 0 |
| Kind (xboxsx-930) | 13 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_DETECTED_PREY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 12 [EVENT_SHOCKING_PLANTED_EXPLOSIVE](EVENT_SHOCKING_PLANTED_EXPLOSIVE.md), kind 14 [EVENT_ANIMAL_DETECTED_PREDATOR](EVENT_ANIMAL_DETECTED_PREDATOR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
