---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_THREAT_RESPONSE_RANGE

```c
// 0x30E8571B2AD85E6A
void _SET_THREAT_RESPONSE_RANGE(Entity p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508E00",
 "calls": 57,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_THREAT_RESPONSE_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, float, float) -> FUN_14450fa70: ped component FUN_144ef6280 +0x174 and +0x178 = the two floats; calls (ped, 0, 0), (ped, 0, 30.0), (-1, -1) beside SET_PED_RELATIONSHIP_GROUP_HASH, combat and flee attributes; neighbour of 0x57B3 (+0x17c); meaning unknown, order 57B3 < 30E8 kept"
}
```
