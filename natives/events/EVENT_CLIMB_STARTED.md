---
group: 0
kind: 549
id: "0xADD35FE1"
---
## EVENT_CLIMB_STARTED

| | |
|---|---|
| Id | `0xADD35FE1` |
| Group | 0 |
| Kind (xboxsx-930) | 549 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CLIMB_STARTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 548 [_0x2744B513](_0x2744B513.md), kind 550 [EVENT_CLIMB_ENDED](EVENT_CLIMB_ENDED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
