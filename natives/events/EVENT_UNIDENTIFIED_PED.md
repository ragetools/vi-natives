---
group: 0
kind: 269
id: "0x687E3ABA"
---
## EVENT_UNIDENTIFIED_PED

| | |
|---|---|
| Id | `0x687E3ABA` |
| Group | 0 |
| Kind (xboxsx-930) | 269 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_UNIDENTIFIED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 268 [_0x4FC5F7A9](_0x4FC5F7A9.md), kind 270 [EVENT_VEHICLE_COLLISION](EVENT_VEHICLE_COLLISION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
