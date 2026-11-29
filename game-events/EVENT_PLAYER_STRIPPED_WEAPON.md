---
group: 0
kind: 101
id: "0xB1C5FC59"
---
## EVENT_PLAYER_STRIPPED_WEAPON

| | |
|---|---|
| Id | `0xB1C5FC59` |
| Group | 0 |
| Kind (xboxsx-930) | 101 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_STRIPPED_WEAPON")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 100 [_0xDB08A9E2](_0xDB08A9E2.md), kind 102 [EVENT_PLAYER_COLLISION_WITH_PED](EVENT_PLAYER_COLLISION_WITH_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
