---
group: 0
kind: 99
id: "0x52AE9189"
---
## EVENT_PLAYER_PROMPT_TRIGGERED

| | |
|---|---|
| Id | `0x52AE9189` |
| Group | 0 |
| Kind (xboxsx-930) | 99 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_PROMPT_TRIGGERED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 98 [_0x97A4BC9A](_0x97A4BC9A.md), kind 100 [_0xDB08A9E2](_0xDB08A9E2.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
