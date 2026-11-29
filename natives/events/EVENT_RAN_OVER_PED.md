---
group: 0
kind: 121
id: "0x14B1352F"
---
## EVENT_RAN_OVER_PED

| | |
|---|---|
| Id | `0x14B1352F` |
| Group | 0 |
| Kind (xboxsx-930) | 121 |
| Seen while the game ran | yes |
| Data size | 32 bytes |

The id is `joaat("EVENT_RAN_OVER_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 120 [EVENT_PULLED_FROM_MOUNT](EVENT_PULLED_FROM_MOUNT.md), kind 122 [EVENT_REACTION_COMBAT_VICTORY](EVENT_REACTION_COMBAT_VICTORY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 32.
