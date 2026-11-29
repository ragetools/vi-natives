---
group: 0
kind: 164
id: "0x4BC7A356"
---
## EVENT_SHOCKING_FLEEING_VEHICLE

| | |
|---|---|
| Id | `0x4BC7A356` |
| Group | 0 |
| Kind (xboxsx-930) | 164 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_FLEEING_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 163 [EVENT_SHOCKING_FLEEING_PED](EVENT_SHOCKING_FLEEING_PED.md), kind 165 [EVENT_SHOT_FIRED](EVENT_SHOT_FIRED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
