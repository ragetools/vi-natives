---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_DISPATCHED_LAW_PEDS_FOR_PED

```c
// 0x81699B9B6375D40C
void _GET_DISPATCHED_LAW_PEDS_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E85290",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_GET_DISPATCHED_LAW_PEDS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, itemset) void: 1408bc530, 1403f1440(...,0x6e), 1412fee50 fill the itemset; scripts call it on PLAYER_PED_ID when GET_PLAYER_WANTED_LEVEL > 0 and read peds with _GET_ENTITY_FROM_ITEM; must sort before _GET_ELEMENTS_OF_OUTFIT"
}
```
