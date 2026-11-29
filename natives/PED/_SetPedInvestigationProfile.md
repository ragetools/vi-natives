---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_INVESTIGATION_PROFILE

```c
// 0xA2EC0942BAD52D3C
void _SET_PED_INVESTIGATION_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD92E0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_INVESTIGATION_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): targeting component FUN_144ef6280 profile slot +0x160 (FUN_142d9eb50), rebuilds component slot 0xb (FUN_144f20050) via FUN_14136b7b0; paired in scripts with 0x6B61 (slot +0x158); bracket SET_PED_INC.. < x < SET_PED_IS_IGNORED..; profile kind guessed"
}
```
