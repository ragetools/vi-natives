---
group: 0
kind: 276
id: "0xED53F1A6"
---
## EVENT_ENTITY_BROKEN

| | |
|---|---|
| Id | `0xED53F1A6` |
| Group | 0 |
| Kind (xboxsx-930) | 276 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_BROKEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 275 [EVENT_ENTITY_DAMAGED](EVENT_ENTITY_DAMAGED.md), kind 277 [EVENT_ENTITY_DESTROYED](EVENT_ENTITY_DESTROYED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
