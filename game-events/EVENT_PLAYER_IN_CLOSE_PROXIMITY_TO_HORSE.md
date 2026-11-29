---
group: 0
kind: 21
id: "0x4E3837CD"
---
## EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE

| | |
|---|---|
| Id | `0x4E3837CD` |
| Group | 0 |
| Kind (xboxsx-930) | 21 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 20 [EVENT_CALM_HORSE](EVENT_CALM_HORSE.md), kind 22 [EVENT_CALL_FOR_BACKUP](EVENT_CALL_FOR_BACKUP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
