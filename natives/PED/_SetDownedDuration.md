---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DOWNED_DURATION

```c
// 0xBF02DDDA499ADDB5
void _SET_DOWNED_DURATION(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD66E0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_DOWNED_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): component 0x15 (FUN_145049640, created on demand; also holds SET_PED_CAN_BE_INCAPACITATED +0x124) +0x4d4 = float; values -1,0,3,10,14, set beside the incapacitation flag setters; sorts SET_D.. before SET_DRIVER_ABILITY; meaning of the float is a guess"
}
```
