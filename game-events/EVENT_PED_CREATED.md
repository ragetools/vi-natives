---
group: 0
kind: 278
id: "0x2BDD985F"
---
## EVENT_PED_CREATED

| | |
|---|---|
| Id | `0x2BDD985F` |
| Group | 0 |
| Kind (xboxsx-930) | 278 |
| Seen while the game ran | yes |
| Data size | unknown |

The id is `joaat("EVENT_PED_CREATED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 277 [EVENT_ENTITY_DESTROYED](EVENT_ENTITY_DESTROYED.md), kind 279 [EVENT_PED_DESTROYED](EVENT_PED_DESTROYED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
