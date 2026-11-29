---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_PED_TRAIT

```c
// 0x3CA1D725E547A8A6
void _ADD_PED_TRAIT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC65B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ADD_PED_TRAIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> 144bef760: ped component 144ef6280 (class 0x60000, the one _REQUEST_PED_STATE uses) -> 142d9ec10 appends the hash to the growable set +0x148 (count +0x150, capacity +0x152) unless present; one call with 0xA5F07D2E; bracket _ADD_PED_STAY_OUT_VOLUME..ADD_SCENARIO_BLOCKING_AREA so ADD_PED_STATE cannot sort; word guessed"
}
```
