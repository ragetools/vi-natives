---
group: 0
kind: 8
id: "0x585BFA9F"
---
## EVENT_AMBIENT_CONTENT

| | |
|---|---|
| Id | `0x585BFA9F` |
| Group | 0 |
| Kind (xboxsx-930) | 8 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_AMBIENT_CONTENT")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 7 [EVENT_ACQUAINTANCE_PED_THIEF](EVENT_ACQUAINTANCE_PED_THIEF.md), kind 9 [EVENT_INTERACTION](EVENT_INTERACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
