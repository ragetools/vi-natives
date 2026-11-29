---
group: 0
kind: 79
id: "0x71C874AC"
---
## EVENT_OPEN_DOOR

| | |
|---|---|
| Id | `0x71C874AC` |
| Group | 0 |
| Kind (xboxsx-930) | 79 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_OPEN_DOOR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 78 [EVENT_CATCH_ITEM](EVENT_CATCH_ITEM.md), kind 80 [EVENT_LOCKED_DOOR](EVENT_LOCKED_DOOR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
