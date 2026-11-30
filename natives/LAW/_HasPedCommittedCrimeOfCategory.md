---
ns: LAW
aliases: ["_HAS_ENTITY_TRIGGERED_EVENT_AGAINST_ENTITY"]
confidence: rage.tools estimate low
---
## _HAS_PED_COMMITTED_CRIME_OF_CATEGORY

```c
// 0x15FA506FF1BA23FF
BOOL _HAS_PED_COMMITTED_CRIME_OF_CATEGORY(Entity p0, int p1, Entity p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1B020",
 "calls": 187,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_HAS_PED_COMMITTED_CRIME_OF_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "140d36890 on the entity law component (144fc04a0, also _GET_PED_CRIMES_ENTRY) tests its crime records of a category against an optional ped; scripts test (PLAYER_PED_ID,0,PLAYER_PED_ID,1) beside _GET_WANTED_INCIDENT_FOR_PED."
}
```
