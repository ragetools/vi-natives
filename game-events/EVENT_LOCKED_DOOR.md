---
group: 0
kind: 80
id: "0x2DE2BE7E"
---
## EVENT_LOCKED_DOOR

| | |
|---|---|
| Id | `0x2DE2BE7E` |
| Group | 0 |
| Kind (xboxsx-930) | 80 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LOCKED_DOOR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 79 [EVENT_OPEN_DOOR](EVENT_OPEN_DOOR.md), kind 81 [EVENT_BUILDING_ALARM](EVENT_BUILDING_ALARM.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
