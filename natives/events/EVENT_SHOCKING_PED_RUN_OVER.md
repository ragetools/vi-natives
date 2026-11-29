---
group: 0
kind: 199
id: "0xB1DF27FD"
---
## EVENT_SHOCKING_PED_RUN_OVER

| | |
|---|---|
| Id | `0xB1DF27FD` |
| Group | 0 |
| Kind (xboxsx-930) | 199 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_RUN_OVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 198 [EVENT_SHOCKING_PAIN_VOCALIZATION](EVENT_SHOCKING_PAIN_VOCALIZATION.md), kind 200 [EVENT_SHOCKING_PED_SCREAMED](EVENT_SHOCKING_PED_SCREAMED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
