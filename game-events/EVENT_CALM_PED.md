---
group: 0
kind: 309
id: "0x89AB08C3"
---
## EVENT_CALM_PED

| | |
|---|---|
| Id | `0x89AB08C3` |
| Group | 0 |
| Kind (xboxsx-930) | 309 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CALM_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 308 [EVENT_MISS_INTENDED_TARGET](EVENT_MISS_INTENDED_TARGET.md), kind 310 [EVENT_PED_WHISTLE](EVENT_PED_WHISTLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
