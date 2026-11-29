---
group: 0
kind: 157
id: "0x9AF69828"
---
## EVENT_SHOCKING_ENTITY_LASSOED

| | |
|---|---|
| Id | `0x9AF69828` |
| Group | 0 |
| Kind (xboxsx-930) | 157 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_ENTITY_LASSOED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 156 [EVENT_SHOCKING_ENTERED_INTERIOR](EVENT_SHOCKING_ENTERED_INTERIOR.md), kind 158 [EVENT_SHOCKING_ENTITY_HOGTIED](EVENT_SHOCKING_ENTITY_HOGTIED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
