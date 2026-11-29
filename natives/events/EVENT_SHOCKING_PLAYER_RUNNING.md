---
group: 0
kind: 207
id: "0x0FF7DE6D"
---
## EVENT_SHOCKING_PLAYER_RUNNING

| | |
|---|---|
| Id | `0x0FF7DE6D` |
| Group | 0 |
| Kind (xboxsx-930) | 207 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_RUNNING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 206 [EVENT_SHOCKING_PLAYER_RESTING](EVENT_SHOCKING_PLAYER_RESTING.md), kind 208 [EVENT_SHOCKING_PLAYER_CROUCHING](EVENT_SHOCKING_PLAYER_CROUCHING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
