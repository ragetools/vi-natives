---
group: 0
kind: 38
id: "0x6AFC39AD"
---
## EVENT_ENTITY_HOGTIED

| | |
|---|---|
| Id | `0x6AFC39AD` |
| Group | 0 |
| Kind (xboxsx-930) | 38 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_HOGTIED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 37 [EVENT_ENTITY_DISARMED](EVENT_ENTITY_DISARMED.md), kind 39 [EVENT_EXPLOSION](EVENT_EXPLOSION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
