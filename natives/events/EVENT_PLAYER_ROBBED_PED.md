---
group: 0
kind: 112
id: "0x319BB142"
---
## EVENT_PLAYER_ROBBED_PED

| | |
|---|---|
| Id | `0x319BB142` |
| Group | 0 |
| Kind (xboxsx-930) | 112 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_ROBBED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 111 [EVENT_PLAYER_SIM_UPDATE](EVENT_PLAYER_SIM_UPDATE.md), kind 113 [EVENT_POTENTIAL_BE_WALKED_INTO](EVENT_POTENTIAL_BE_WALKED_INTO.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
