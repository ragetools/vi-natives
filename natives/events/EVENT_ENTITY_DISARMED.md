---
group: 0
kind: 37
id: "0x42617404"
---
## EVENT_ENTITY_DISARMED

| | |
|---|---|
| Id | `0x42617404` |
| Group | 0 |
| Kind (xboxsx-930) | 37 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_DISARMED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 36 [EVENT_DUMMY_CONVERSION](EVENT_DUMMY_CONVERSION.md), kind 38 [EVENT_ENTITY_HOGTIED](EVENT_ENTITY_HOGTIED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
