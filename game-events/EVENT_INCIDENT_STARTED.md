---
group: 0
kind: 417
id: "0xC1387E18"
---
## EVENT_INCIDENT_STARTED

| | |
|---|---|
| Id | `0xC1387E18` |
| Group | 0 |
| Kind (xboxsx-930) | 417 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INCIDENT_STARTED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 416 [_0x049D8C51](_0x049D8C51.md), kind 418 [EVENT_INCIDENT_ENDED](EVENT_INCIDENT_ENDED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
