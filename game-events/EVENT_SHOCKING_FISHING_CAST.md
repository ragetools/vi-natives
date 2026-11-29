---
group: 0
kind: 162
id: "0xCF29CFED"
---
## EVENT_SHOCKING_FISHING_CAST

| | |
|---|---|
| Id | `0xCF29CFED` |
| Group | 0 |
| Kind (xboxsx-930) | 162 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_FISHING_CAST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 161 [EVENT_SHOCKING_FIRE](EVENT_SHOCKING_FIRE.md), kind 163 [EVENT_SHOCKING_FLEEING_PED](EVENT_SHOCKING_FLEEING_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
