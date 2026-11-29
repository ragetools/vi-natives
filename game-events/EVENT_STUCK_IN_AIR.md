---
group: 0
kind: 266
id: "0xD8A57B9E"
---
## EVENT_STUCK_IN_AIR

| | |
|---|---|
| Id | `0xD8A57B9E` |
| Group | 0 |
| Kind (xboxsx-930) | 266 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_STUCK_IN_AIR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 265 [EVENT_STATIC_COUNT_REACHED_MAX](EVENT_STATIC_COUNT_REACHED_MAX.md), kind 267 [_0x6A2E9047](_0x6A2E9047.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
