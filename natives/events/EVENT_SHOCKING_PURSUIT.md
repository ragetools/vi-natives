---
group: 0
kind: 139
id: "0x32750C56"
---
## EVENT_SHOCKING_PURSUIT

| | |
|---|---|
| Id | `0x32750C56` |
| Group | 0 |
| Kind (xboxsx-930) | 139 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PURSUIT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 138 [EVENT_SHOCKING_CAR_ALARM](EVENT_SHOCKING_CAR_ALARM.md), kind 140 [EVENT_SHOCKING_CAR_CRASH](EVENT_SHOCKING_CAR_CRASH.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
