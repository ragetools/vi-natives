---
group: 0
kind: 158
id: "0xA0847427"
---
## EVENT_SHOCKING_ENTITY_HOGTIED

| | |
|---|---|
| Id | `0xA0847427` |
| Group | 0 |
| Kind (xboxsx-930) | 158 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_ENTITY_HOGTIED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 157 [EVENT_SHOCKING_ENTITY_LASSOED](EVENT_SHOCKING_ENTITY_LASSOED.md), kind 159 [EVENT_SHOCKING_EQUIPPED_MASK](EVENT_SHOCKING_EQUIPPED_MASK.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
