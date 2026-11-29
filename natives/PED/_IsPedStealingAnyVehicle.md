---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_STEALING_ANY_VEHICLE

```c
// 0xEA1AD4B9D17F9CB9
BOOL _IS_PED_STEALING_ANY_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF6340",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_STEALING_ANY_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 140fd13d0: the vehicle the ped is entering (140a88ac0), then 14385dbb0, the test BE80 runs for a given vehicle (ped not yet in it, 144fc0db0 driver/ownership checks); scripts set the same crime flag 0x800000 as 2C94(ped,1); \"stealing\" is inferred"
}
```
