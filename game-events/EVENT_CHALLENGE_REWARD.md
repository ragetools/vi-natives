---
group: 0
kind: 317
id: "0xDB3269D0"
---
## EVENT_CHALLENGE_REWARD

| | |
|---|---|
| Id | `0xDB3269D0` |
| Group | 0 |
| Kind (xboxsx-930) | 317 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CHALLENGE_REWARD")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 316 [EVENT_WAIT_FOR_INTERACTION](EVENT_WAIT_FOR_INTERACTION.md), kind 318 [EVENT_OBJECT_INTERACTION](EVENT_OBJECT_INTERACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
