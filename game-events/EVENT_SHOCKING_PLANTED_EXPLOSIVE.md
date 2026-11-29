---
group: 0
kind: 12
id: "0x3FFBC15B"
---
## EVENT_SHOCKING_PLANTED_EXPLOSIVE

| | |
|---|---|
| Id | `0x3FFBC15B` |
| Group | 0 |
| Kind (xboxsx-930) | 12 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLANTED_EXPLOSIVE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 11 [EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE](EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE.md), kind 13 [EVENT_ANIMAL_DETECTED_PREY](EVENT_ANIMAL_DETECTED_PREY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
