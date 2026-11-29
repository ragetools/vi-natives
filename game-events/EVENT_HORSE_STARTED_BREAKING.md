---
group: 0
kind: 312
id: "0xE201BC38"
---
## EVENT_HORSE_STARTED_BREAKING

| | |
|---|---|
| Id | `0xE201BC38` |
| Group | 0 |
| Kind (xboxsx-930) | 312 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HORSE_STARTED_BREAKING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 311 [EVENT_PLAYER_DEBUG_TELEPORTED](EVENT_PLAYER_DEBUG_TELEPORTED.md), kind 313 [EVENT_HORSE_BROKEN](EVENT_HORSE_BROKEN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
