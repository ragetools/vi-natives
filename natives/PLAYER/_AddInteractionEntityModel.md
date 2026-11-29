---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_INTERACTION_ENTITY_MODEL

```c
// 0x029900C58121D059
void _ADD_INTERACTION_ENTITY_MODEL(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FBED0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_INTERACTION_ENTITY_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit key): FUN_1417b81e0 -> FUN_1417b81f0 on interaction manager DAT_14a9b3e18 inserts the key into a hash set at +0x7be0/+0x7be8 (lazily allocated, count +0x7bf0); scripts pass GET_ENTITY_MODEL(entity) of carried props or fixed 64-bit ids after 0x0E65466DBDACA6B2; purpose of the set unknown"
}
```
