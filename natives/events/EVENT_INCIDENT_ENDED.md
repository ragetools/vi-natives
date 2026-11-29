---
group: 0
kind: 418
id: "0xACF242B7"
---
## EVENT_INCIDENT_ENDED

| | |
|---|---|
| Id | `0xACF242B7` |
| Group | 0 |
| Kind (xboxsx-930) | 418 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INCIDENT_ENDED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 417 [EVENT_INCIDENT_STARTED](EVENT_INCIDENT_STARTED.md), kind 419 [_0x6E06A321](_0x6E06A321.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
