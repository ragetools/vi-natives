---
group: 0
kind: 102
id: "0x12F893C4"
---
## EVENT_PLAYER_COLLISION_WITH_PED

| | |
|---|---|
| Id | `0x12F893C4` |
| Group | 0 |
| Kind (xboxsx-930) | 102 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_COLLISION_WITH_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 101 [EVENT_PLAYER_STRIPPED_WEAPON](EVENT_PLAYER_STRIPPED_WEAPON.md), kind 103 [EVENT_PLAYER_HAT_KNOCKED_OFF](EVENT_PLAYER_HAT_KNOCKED_OFF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
