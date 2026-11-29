---
group: 0
kind: 446
id: "0x7D6FD320"
---
## EVENT_ENTITY_INTERACTION_EVENT

| | |
|---|---|
| Id | `0x7D6FD320` |
| Group | 0 |
| Kind (xboxsx-930) | 446 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_INTERACTION_EVENT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 445 [_0xF8DEC821](_0xF8DEC821.md), kind 447 [_0x1090653E](_0x1090653E.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
