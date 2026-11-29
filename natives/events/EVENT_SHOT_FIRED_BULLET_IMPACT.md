---
group: 0
kind: 259
id: "0xA62B9EBA"
---
## EVENT_SHOT_FIRED_BULLET_IMPACT

| | |
|---|---|
| Id | `0xA62B9EBA` |
| Group | 0 |
| Kind (xboxsx-930) | 259 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOT_FIRED_BULLET_IMPACT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 258 [_0x5E8AEDB5](_0x5E8AEDB5.md), kind 260 [EVENT_SHOT_FIRED_WHIZZED_BY](EVENT_SHOT_FIRED_WHIZZED_BY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
