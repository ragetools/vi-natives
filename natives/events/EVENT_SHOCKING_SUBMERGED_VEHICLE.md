---
group: 0
kind: 234
id: "0x8725BA7C"
---
## EVENT_SHOCKING_SUBMERGED_VEHICLE

| | |
|---|---|
| Id | `0x8725BA7C` |
| Group | 0 |
| Kind (xboxsx-930) | 234 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SUBMERGED_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 233 [EVENT_SHOCKING_SEEN_WEAPON_THREAT](EVENT_SHOCKING_SEEN_WEAPON_THREAT.md), kind 235 [EVENT_SHOCKING_WINDOW_SMASHED](EVENT_SHOCKING_WINDOW_SMASHED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
