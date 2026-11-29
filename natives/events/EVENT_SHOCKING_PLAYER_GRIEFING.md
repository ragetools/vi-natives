---
group: 0
kind: 205
id: "0xC0475B5F"
---
## EVENT_SHOCKING_PLAYER_GRIEFING

| | |
|---|---|
| Id | `0xC0475B5F` |
| Group | 0 |
| Kind (xboxsx-930) | 205 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_GRIEFING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 204 [EVENT_SHOCKING_PLAYER_ARRIVAL](EVENT_SHOCKING_PLAYER_ARRIVAL.md), kind 206 [EVENT_SHOCKING_PLAYER_RESTING](EVENT_SHOCKING_PLAYER_RESTING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
