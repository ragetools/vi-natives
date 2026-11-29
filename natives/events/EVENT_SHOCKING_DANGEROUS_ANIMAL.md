---
group: 0
kind: 147
id: "0xE04009DC"
---
## EVENT_SHOCKING_DANGEROUS_ANIMAL

| | |
|---|---|
| Id | `0xE04009DC` |
| Group | 0 |
| Kind (xboxsx-930) | 147 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_DANGEROUS_ANIMAL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 146 [EVENT_SHOCKING_CRIME_SCENE](EVENT_SHOCKING_CRIME_SCENE.md), kind 148 [EVENT_SHOCKING_DEAD_BODY](EVENT_SHOCKING_DEAD_BODY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
