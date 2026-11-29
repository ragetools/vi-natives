---
group: 0
kind: 286
id: "0xCF3B2D41"
---
## EVENT_STAT_VALUE_CHANGED

| | |
|---|---|
| Id | `0xCF3B2D41` |
| Group | 0 |
| Kind (xboxsx-930) | 286 |
| Seen while the game ran | yes |
| Data size | 24 bytes |

The id is `joaat("EVENT_STAT_VALUE_CHANGED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 285 [EVENT_SCENARIO_FORCE_ACTION](EVENT_SCENARIO_FORCE_ACTION.md), kind 287 [_0x68E996AB](_0x68E996AB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 24.
