---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _UPDATE_PERSCHAR_FROM_PED

```c
// 0x6432F9AB2B49EBE8
void _UPDATE_PERSCHAR_FROM_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDCC80",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_UPDATE_PERSCHAR_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar): FUN_1459d8980 resolves the perschar (FUN_140445600) and FUN_1459d89b0 uses record+0x38 (the ped) and +0x40 to copy ped state back (FUN_1459d8a40, FUN_141faf9a0, FUN_140e93490); always called just before _RELEASE_PERSCHAR_OWNERSHIP; bracket UPDATE_NAVMESH_BLOCKING_OBJECT < x < WAS_PED_KILLED_BY_STEALTH"
}
```
