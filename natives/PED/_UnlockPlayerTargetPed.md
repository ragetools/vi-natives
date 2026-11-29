---
ns: PED
confidence: rage.tools estimate low
---
## _UNLOCK_PLAYER_TARGET_PED

```c
// 0xC4988E95A49C8290
void _UNLOCK_PLAYER_TARGET_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9A40",
 "calls": 42,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_UNLOCK_PLAYER_TARGET_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed): FUN_143cdb6f0 takes the local player ped (FUN_14520d610), its component FUN_144da6540 +0x10c8 and calls FUN_143530200(it, ped); effect unknown"
}
```
