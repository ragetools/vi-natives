---
group: 0
kind: 274
id: "0x2DEA4697"
---
## EVENT_DISTURBANCE

| | |
|---|---|
| Id | `0x2DEA4697` |
| Group | 0 |
| Kind (xboxsx-930) | 274 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DISTURBANCE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 273 [EVENT_WHISTLING_HEARD](EVENT_WHISTLING_HEARD.md), kind 275 [EVENT_ENTITY_DAMAGED](EVENT_ENTITY_DAMAGED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
