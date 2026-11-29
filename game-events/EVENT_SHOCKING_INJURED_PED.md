---
group: 0
kind: 181
id: "0x5ECB6945"
---
## EVENT_SHOCKING_INJURED_PED

| | |
|---|---|
| Id | `0x5ECB6945` |
| Group | 0 |
| Kind (xboxsx-930) | 181 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_INJURED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 180 [EVENT_SHOCKING_IN_DANGEROUS_VEHICLE](EVENT_SHOCKING_IN_DANGEROUS_VEHICLE.md), kind 182 [EVENT_SHOCKING_LAW_ARRESTING_CRIMINAL](EVENT_SHOCKING_LAW_ARRESTING_CRIMINAL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
