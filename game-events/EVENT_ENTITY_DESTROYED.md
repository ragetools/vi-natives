---
group: 0
kind: 277
id: "0x7FDA4C5A"
---
## EVENT_ENTITY_DESTROYED

| | |
|---|---|
| Id | `0x7FDA4C5A` |
| Group | 0 |
| Kind (xboxsx-930) | 277 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_DESTROYED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 276 [EVENT_ENTITY_BROKEN](EVENT_ENTITY_BROKEN.md), kind 278 [EVENT_PED_CREATED](EVENT_PED_CREATED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
