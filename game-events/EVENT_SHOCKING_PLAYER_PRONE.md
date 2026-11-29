---
group: 0
kind: 209
id: "0x41AC85D6"
---
## EVENT_SHOCKING_PLAYER_PRONE

| | |
|---|---|
| Id | `0x41AC85D6` |
| Group | 0 |
| Kind (xboxsx-930) | 209 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_PRONE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 208 [EVENT_SHOCKING_PLAYER_CROUCHING](EVENT_SHOCKING_PLAYER_CROUCHING.md), kind 210 [EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION](EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
