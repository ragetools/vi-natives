---
group: 0
kind: 373
id: "0x63FBE022"
---
## EVENT_BREAKOUT

| | |
|---|---|
| Id | `0x63FBE022` |
| Group | 0 |
| Kind (xboxsx-930) | 373 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_BREAKOUT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 372 [EVENT_BREACH_INTERIOR](EVENT_BREACH_INTERIOR.md), kind 374 [_0xA07CB93C](_0xA07CB93C.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
