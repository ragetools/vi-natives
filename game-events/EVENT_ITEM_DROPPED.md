---
group: 0
kind: 397
id: "0x8F6E91D9"
---
## EVENT_ITEM_DROPPED

| | |
|---|---|
| Id | `0x8F6E91D9` |
| Group | 0 |
| Kind (xboxsx-930) | 397 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ITEM_DROPPED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 396 [_0xE5953DD5](_0xE5953DD5.md), kind 398 [_0x5CC05A62](_0x5CC05A62.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
