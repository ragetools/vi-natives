---
group: 0
kind: 332
id: "0x63813030"
---
## EVENT_CHALLENGE_GOAL_UPDATE

| | |
|---|---|
| Id | `0x63813030` |
| Group | 0 |
| Kind (xboxsx-930) | 332 |
| Seen while the game ran | yes |
| Data size | 4 bytes |

The id is `joaat("EVENT_CHALLENGE_GOAL_UPDATE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 331 [EVENT_CHALLENGE_GOAL_COMPLETE](EVENT_CHALLENGE_GOAL_COMPLETE.md), kind 333 [_0xC9AEA93D](_0xC9AEA93D.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 4.
