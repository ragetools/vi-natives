---
group: 0
kind: 294
id: "0x4B782E94"
---
## EVENT_HOGTIED

| | |
|---|---|
| Id | `0x4B782E94` |
| Group | 0 |
| Kind (xboxsx-930) | 294 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HOGTIED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 293 [EVENT_TRANSITION_TO_HOGTIED](EVENT_TRANSITION_TO_HOGTIED.md), kind 295 [EVENT_GET_UP](EVENT_GET_UP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
