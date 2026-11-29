---
group: 0
kind: 372
id: "0xA3971281"
---
## EVENT_BREACH_INTERIOR

| | |
|---|---|
| Id | `0xA3971281` |
| Group | 0 |
| Kind (xboxsx-930) | 372 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_BREACH_INTERIOR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 371 [_0x58FF10FF](_0x58FF10FF.md), kind 373 [EVENT_BREAKOUT](EVENT_BREAKOUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
