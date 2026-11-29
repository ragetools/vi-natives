---
group: 0
kind: 254
id: "0xC3B89B1B"
---
## EVENT_POTENTIAL_CRIME

| | |
|---|---|
| Id | `0xC3B89B1B` |
| Group | 0 |
| Kind (xboxsx-930) | 254 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_CRIME")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 253 [EVENT_CRIME_WITNESSED](EVENT_CRIME_WITNESSED.md), kind 255 [EVENT_POTENTIAL_THREAT_APPROACHING](EVENT_POTENTIAL_THREAT_APPROACHING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
