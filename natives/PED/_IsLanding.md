---
ns: PED
confidence: rage.tools estimate low
---
## _IS_LANDING

```c
// 0x4B0F7F64F0F68A14
int _IS_LANDING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF950",
 "calls": 40,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_LANDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: resolves the ped and always returns 0; scripts chain it after IS_PED_FALLING and GET_PED_PARACHUTE_STATE != -1 as one more in-air state; only the bracket IS_INSTANTLY_FILL_PED_POPULATION_FINISHED..IS_LOOK_INVERTED bounds the name"
}
```
