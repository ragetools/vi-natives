---
group: 0
kind: 161
id: "0x3900714D"
---
## EVENT_SHOCKING_FIRE

| | |
|---|---|
| Id | `0x3900714D` |
| Group | 0 |
| Kind (xboxsx-930) | 161 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_FIRE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 160 [EVENT_SHOCKING_EXPLOSION](EVENT_SHOCKING_EXPLOSION.md), kind 162 [EVENT_SHOCKING_FISHING_CAST](EVENT_SHOCKING_FISHING_CAST.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
