---
group: 0
kind: 310
id: "0x4F1BB748"
---
## EVENT_PED_WHISTLE

| | |
|---|---|
| Id | `0x4F1BB748` |
| Group | 0 |
| Kind (xboxsx-930) | 310 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_WHISTLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 309 [EVENT_CALM_PED](EVENT_CALM_PED.md), kind 311 [EVENT_PLAYER_DEBUG_TELEPORTED](EVENT_PLAYER_DEBUG_TELEPORTED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
