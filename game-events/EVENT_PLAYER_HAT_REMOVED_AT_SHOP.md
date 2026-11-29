---
group: 0
kind: 104
id: "0x1DB4E259"
---
## EVENT_PLAYER_HAT_REMOVED_AT_SHOP

| | |
|---|---|
| Id | `0x1DB4E259` |
| Group | 0 |
| Kind (xboxsx-930) | 104 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_HAT_REMOVED_AT_SHOP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 103 [EVENT_PLAYER_HAT_KNOCKED_OFF](EVENT_PLAYER_HAT_KNOCKED_OFF.md), kind 105 [EVENT_PED_HAT_KNOCKED_OFF](EVENT_PED_HAT_KNOCKED_OFF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
