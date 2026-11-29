---
group: 0
kind: 260
id: "0xBE4F7341"
---
## EVENT_SHOT_FIRED_WHIZZED_BY

| | |
|---|---|
| Id | `0xBE4F7341` |
| Group | 0 |
| Kind (xboxsx-930) | 260 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOT_FIRED_WHIZZED_BY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 259 [EVENT_SHOT_FIRED_BULLET_IMPACT](EVENT_SHOT_FIRED_BULLET_IMPACT.md), kind 261 [_0x911F4999](_0x911F4999.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
