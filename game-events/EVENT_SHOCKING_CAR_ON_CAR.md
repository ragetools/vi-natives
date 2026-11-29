---
group: 0
kind: 145
id: "0xF51F5F50"
---
## EVENT_SHOCKING_CAR_ON_CAR

| | |
|---|---|
| Id | `0xF51F5F50` |
| Group | 0 |
| Kind (xboxsx-930) | 145 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_CAR_ON_CAR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 144 [EVENT_SHOCKING_CAR_PILE_UP](EVENT_SHOCKING_CAR_PILE_UP.md), kind 146 [EVENT_SHOCKING_CRIME_SCENE](EVENT_SHOCKING_CRIME_SCENE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
