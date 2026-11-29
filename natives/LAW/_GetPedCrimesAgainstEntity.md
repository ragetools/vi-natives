---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_PED_CRIMES_AGAINST_ENTITY

```c
// 0x6FA1A1E83DD2C8BE
int _GET_PED_CRIMES_AGAINST_ENTITY(Entity p0, int p1, Entity p2, Any* p3);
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
 "rva": "0x03C1AE40",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_PED_CRIMES_AGAINST_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, category, ped or null, &array) -> count: 141dccde0, same signature and use as 0x5637/0x1B17; scripts call (PLAYER_PED_ID, 0, PLAYER_PED_ID, &ids) then read each id with 0xB508 and collect record.f_20 lists; which filter distinguishes it is not traced"
}
```
