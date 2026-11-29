---
group: 0
kind: 628
id: "0x050F67AB"
---
## EVENT_ANIMAL_INTERACTION

| | |
|---|---|
| Id | `0x050F67AB` |
| Group | 0 |
| Kind (xboxsx-930) | 628 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_INTERACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 627 [_0xC6DECCC0](_0xC6DECCC0.md), kind 629 [_0x4F576AB3](_0x4F576AB3.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
