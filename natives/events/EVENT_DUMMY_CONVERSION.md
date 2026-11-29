---
group: 0
kind: 36
id: "0xEE54986F"
---
## EVENT_DUMMY_CONVERSION

| | |
|---|---|
| Id | `0xEE54986F` |
| Group | 0 |
| Kind (xboxsx-930) | 36 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DUMMY_CONVERSION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 35 [EVENT_DRAGGED_OUT_CAR](EVENT_DRAGGED_OUT_CAR.md), kind 37 [EVENT_ENTITY_DISARMED](EVENT_ENTITY_DISARMED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
