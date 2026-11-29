---
group: 0
kind: 22
id: "0xEF5F96FC"
---
## EVENT_CALL_FOR_BACKUP

| | |
|---|---|
| Id | `0xEF5F96FC` |
| Group | 0 |
| Kind (xboxsx-930) | 22 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CALL_FOR_BACKUP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 21 [EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE](EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE.md), kind 23 [EVENT_CALL_FOR_COVER](EVENT_CALL_FOR_COVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
