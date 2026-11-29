---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_LYING_ON_GROUND

```c
// 0xDD4463DDB0170BA1
BOOL _IS_PED_LYING_ON_GROUND(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1020",
 "calls": 88,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_LYING_ON_GROUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> component slot 0x38 (FUN_1450f21c0) -> FUN_14535ccd0(comp, 1, 1): physics instance state test (+0x4ac low nibble, +0x4c0 against bound count / 3, position delta threshold); used as IS_PED_RAGDOLL or this, and with IS_PED_FALLING_OVER; the model guess IS_PED_KNOCKED_OUT sorts below _IS_PED_LEADING_ANY_GROUP (0x4bd0fa0)"
}
```
