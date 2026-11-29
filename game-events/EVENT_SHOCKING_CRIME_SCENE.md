---
group: 0
kind: 146
id: "0x46F90E68"
---
## EVENT_SHOCKING_CRIME_SCENE

| | |
|---|---|
| Id | `0x46F90E68` |
| Group | 0 |
| Kind (xboxsx-930) | 146 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_CRIME_SCENE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 145 [EVENT_SHOCKING_CAR_ON_CAR](EVENT_SHOCKING_CAR_ON_CAR.md), kind 147 [EVENT_SHOCKING_DANGEROUS_ANIMAL](EVENT_SHOCKING_DANGEROUS_ANIMAL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
