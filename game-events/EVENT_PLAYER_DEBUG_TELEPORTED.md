---
group: 0
kind: 311
id: "0x57D685CA"
---
## EVENT_PLAYER_DEBUG_TELEPORTED

| | |
|---|---|
| Id | `0x57D685CA` |
| Group | 0 |
| Kind (xboxsx-930) | 311 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_DEBUG_TELEPORTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 310 [EVENT_PED_WHISTLE](EVENT_PED_WHISTLE.md), kind 312 [EVENT_HORSE_STARTED_BREAKING](EVENT_HORSE_STARTED_BREAKING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
