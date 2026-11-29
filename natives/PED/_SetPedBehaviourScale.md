---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_BEHAVIOUR_SCALE

```c
// 0xF14EF1058EFF53D6
void _SET_PED_BEHAVIOUR_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDBBF0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_BEHAVIOUR_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float): FUN_144bdf250 -> FUN_144bdd5b0 (ped component 0x20 via FUN_144eda820, sub-object FUN_14578f8a0) stores the float at +0x20; scripts pass 0, 0.1 and 1.0; what it scales is unknown; bracket unordered"
}
```
