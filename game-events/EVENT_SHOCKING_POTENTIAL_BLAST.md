---
group: 0
kind: 211
id: "0xC65DCDDE"
---
## EVENT_SHOCKING_POTENTIAL_BLAST

| | |
|---|---|
| Id | `0xC65DCDDE` |
| Group | 0 |
| Kind (xboxsx-930) | 211 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_POTENTIAL_BLAST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 210 [EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION](EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION.md), kind 212 [EVENT_SHOCKING_PROPERTY_DAMAGE](EVENT_SHOCKING_PROPERTY_DAMAGE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
