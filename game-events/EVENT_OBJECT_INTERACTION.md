---
group: 0
kind: 318
id: "0x98D68310"
---
## EVENT_OBJECT_INTERACTION

| | |
|---|---|
| Id | `0x98D68310` |
| Group | 0 |
| Kind (xboxsx-930) | 318 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_OBJECT_INTERACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 317 [EVENT_CHALLENGE_REWARD](EVENT_CHALLENGE_REWARD.md), kind 319 [EVENT_CONTAINER_INTERACTION](EVENT_CONTAINER_INTERACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
