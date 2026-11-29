---
group: 0
kind: 111
id: "0x18BCBD4D"
---
## EVENT_PLAYER_SIM_UPDATE

| | |
|---|---|
| Id | `0x18BCBD4D` |
| Group | 0 |
| Kind (xboxsx-930) | 111 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_SIM_UPDATE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 110 [EVENT_PLAYER_APPROACHED](EVENT_PLAYER_APPROACHED.md), kind 112 [EVENT_PLAYER_ROBBED_PED](EVENT_PLAYER_ROBBED_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
