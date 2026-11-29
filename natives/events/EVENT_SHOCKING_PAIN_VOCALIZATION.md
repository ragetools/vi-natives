---
group: 0
kind: 198
id: "0xA0562A38"
---
## EVENT_SHOCKING_PAIN_VOCALIZATION

| | |
|---|---|
| Id | `0xA0562A38` |
| Group | 0 |
| Kind (xboxsx-930) | 198 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PAIN_VOCALIZATION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 197 [EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT](EVENT_SHOCKING_NON_VIOLENT_WEAPON_AIMED_AT.md), kind 199 [EVENT_SHOCKING_PED_RUN_OVER](EVENT_SHOCKING_PED_RUN_OVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
