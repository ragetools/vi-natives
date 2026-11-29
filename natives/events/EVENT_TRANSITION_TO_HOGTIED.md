---
group: 0
kind: 293
id: "0xFC687901"
---
## EVENT_TRANSITION_TO_HOGTIED

| | |
|---|---|
| Id | `0xFC687901` |
| Group | 0 |
| Kind (xboxsx-930) | 293 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_TRANSITION_TO_HOGTIED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 292 [_0xBBDD84D5](_0xBBDD84D5.md), kind 294 [EVENT_HOGTIED](EVENT_HOGTIED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
