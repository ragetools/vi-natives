---
group: 0
kind: 19
id: "0x7EF1D354"
---
## EVENT_ANIMAL_PROVOKED

| | |
|---|---|
| Id | `0x7EF1D354` |
| Group | 0 |
| Kind (xboxsx-930) | 19 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ANIMAL_PROVOKED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 18 [EVENT_ANIMAL_TAMING_CALLOUT](EVENT_ANIMAL_TAMING_CALLOUT.md), kind 20 [EVENT_CALM_HORSE](EVENT_CALM_HORSE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
