---
group: 0
kind: 103
id: "0xB34C8368"
---
## EVENT_PLAYER_HAT_KNOCKED_OFF

| | |
|---|---|
| Id | `0xB34C8368` |
| Group | 0 |
| Kind (xboxsx-930) | 103 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_HAT_KNOCKED_OFF")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 102 [EVENT_PLAYER_COLLISION_WITH_PED](EVENT_PLAYER_COLLISION_WITH_PED.md), kind 104 [EVENT_PLAYER_HAT_REMOVED_AT_SHOP](EVENT_PLAYER_HAT_REMOVED_AT_SHOP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
