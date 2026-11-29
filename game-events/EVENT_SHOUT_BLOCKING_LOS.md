---
group: 0
kind: 263
id: "0x476EB02F"
---
## EVENT_SHOUT_BLOCKING_LOS

| | |
|---|---|
| Id | `0x476EB02F` |
| Group | 0 |
| Kind (xboxsx-930) | 263 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOUT_BLOCKING_LOS")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 262 [EVENT_FRIENDLY_AIMED_AT](EVENT_FRIENDLY_AIMED_AT.md), kind 264 [EVENT_SHOUT_TARGET_POSITION](EVENT_SHOUT_TARGET_POSITION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
