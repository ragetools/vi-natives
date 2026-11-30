---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PROXIMITY_RANGE_FOR_PED

```c
// 0x70D4F90A3421A63B
void _SET_PROXIMITY_RANGE_FOR_PED(Ped p0, Hash p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDB320",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PROXIMITY_RANGE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped component 0x20: inserts/updates a hash-keyed float map at +0x2c8/+0x2d0, value clamped to 0..2000. Scripts pass hash 0x517AB3F0 with 50.0 or 150.0."
}
```
