---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_PED_TRAIT

```c
// 0x2FCC5740A93ADE31
void _REMOVE_PED_TRAIT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4630",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_TRAIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, hash) -> 144be54e0: perception component 0x40 (144ef6280) 142d9ee60 removes the hash from list +0x148 (count +0x150), then clears it from the 4 slots of component 0xB (1414aa190); added by 0x3CA1D725E547A8A6 (ADD_PED_STAY_OUT_VOLUME..ADD_SCENARIO_BLOCKING_AREA) with the same literal 0xA5F07D2E; must sort after REMOVE_PED_STAY_OUT_VOLUME, noun is the estimate's"
}
```
