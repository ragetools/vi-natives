---
group: 0
kind: 78
id: "0x817E147F"
---
## EVENT_CATCH_ITEM

| | |
|---|---|
| Id | `0x817E147F` |
| Group | 0 |
| Kind (xboxsx-930) | 78 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CATCH_ITEM")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 77 [EVENT_HITCH_ANIMAL](EVENT_HITCH_ANIMAL.md), kind 79 [EVENT_OPEN_DOOR](EVENT_OPEN_DOOR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
