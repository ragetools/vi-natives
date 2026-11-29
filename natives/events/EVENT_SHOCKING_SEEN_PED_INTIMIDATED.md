---
group: 0
kind: 229
id: "0xCC1D4D67"
---
## EVENT_SHOCKING_SEEN_PED_INTIMIDATED

| | |
|---|---|
| Id | `0xCC1D4D67` |
| Group | 0 |
| Kind (xboxsx-930) | 229 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_PED_INTIMIDATED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 228 [EVENT_SHOCKING_SEEN_PED_ROBBED](EVENT_SHOCKING_SEEN_PED_ROBBED.md), kind 230 [EVENT_HOSTAGE_ACTION](EVENT_HOSTAGE_ACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
