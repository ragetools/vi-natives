---
group: 0
kind: 393
id: "0x5C646371"
---
## EVENT_GRAB_LOOT

| | |
|---|---|
| Id | `0x5C646371` |
| Group | 0 |
| Kind (xboxsx-930) | 393 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_GRAB_LOOT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 392 [_0xED94DE91](_0xED94DE91.md), kind 394 [_0xB1C22F51](_0xB1C22F51.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
