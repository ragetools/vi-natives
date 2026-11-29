---
group: 0
kind: 319
id: "0x5096DA63"
---
## EVENT_CONTAINER_INTERACTION

| | |
|---|---|
| Id | `0x5096DA63` |
| Group | 0 |
| Kind (xboxsx-930) | 319 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CONTAINER_INTERACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 318 [EVENT_OBJECT_INTERACTION](EVENT_OBJECT_INTERACTION.md), kind 320 [_0x8CB61765](_0x8CB61765.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
