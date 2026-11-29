---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_FACTION_CRIME_FOR_ENTITY

```c
// 0xBB220F6518A9D70E
void _SET_FACTION_CRIME_FOR_ENTITY(Entity p0, int p1, Entity p2, int p3, BOOL p4, BOOL p5, float p6, BOOL p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03C15210",
 "calls": 37,
 "arg_cells": 10,
 "return_cells": 0,
 "estimate": "LAW::_SET_FACTION_CRIME_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, faction hash, ped, hash, BOOL, BOOL, float minutes, BOOL): FUN_143c250a0 resolves both handles, converts the float to time (x60000/rate, -1 = none) and submits a record tagged 0xFE21D0CD through FUN_142af4580, the crime/law code that _CLEAR_PED_CRIMES_FOR_FACTION also uses; first hash is \"law\" (0x11CA4541); robbergetawaydriver"
}
```
