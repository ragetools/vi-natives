---
group: 0
kind: 327
id: "0x5C9AF519"
---
## EVENT_REVIVE_ENTITY

| | |
|---|---|
| Id | `0x5C9AF519` |
| Group | 0 |
| Kind (xboxsx-930) | 327 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_REVIVE_ENTITY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 326 [EVENT_SEEN_TERRIFIED_PED](EVENT_SEEN_TERRIFIED_PED.md), kind 328 [EVENT_TRIGGERED_ANIMAL_WRITHE](EVENT_TRIGGERED_ANIMAL_WRITHE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
