---
group: 0
kind: 275
id: "0x18010D37"
---
## EVENT_ENTITY_DAMAGED

| | |
|---|---|
| Id | `0x18010D37` |
| Group | 0 |
| Kind (xboxsx-930) | 275 |
| Seen while the game ran | yes |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_DAMAGED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 274 [EVENT_DISTURBANCE](EVENT_DISTURBANCE.md), kind 276 [EVENT_ENTITY_BROKEN](EVENT_ENTITY_BROKEN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
