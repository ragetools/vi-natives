---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_GAMEPLAY_FEATURES

```c
// 0x20C9AE54C0C7B553
void _ENABLE_GAMEPLAY_FEATURES(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9AB0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_GAMEPLAY_FEATURES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mask): local player (DAT_14ab56e38) comp 0x2002a (FUN_1458a9110), marks dirty (FUN_140a7c530 10,1 / 9,0) and ORs mask into +0x10868 obj +0xc (FUN_1437cf020); pair 0xEF835089D65467A5 (same masks) in the DISABLE_ range; masks 4,8,16,32,48,182,190; called next to SET_PED_USING_ACTION_MODE; sorts before 0x3E8F"
}
```
