---
group: 0
kind: 507
id: "0xE53632F9"
---
## EVENT_VEHICLE_STUCK

| | |
|---|---|
| Id | `0xE53632F9` |
| Group | 0 |
| Kind (xboxsx-930) | 507 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_STUCK")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 506 [EVENT_SCRIPT_GUNSHOT](EVENT_SCRIPT_GUNSHOT.md), kind 508 [_0xB84BD81F](_0xB84BD81F.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
