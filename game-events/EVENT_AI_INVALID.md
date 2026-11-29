---
group: 0
kind: 0
id: "0xB8CA7AB5"
---
## EVENT_AI_INVALID

| | |
|---|---|
| Id | `0xB8CA7AB5` |
| Group | 0 |
| Kind (xboxsx-930) | 0 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_AI_INVALID")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 1 [EVENT_ACQUAINTANCE_PED_DISLIKE](EVENT_ACQUAINTANCE_PED_DISLIKE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
