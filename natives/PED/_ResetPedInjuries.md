---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_INJURIES

```c
// 0x2DBA2FFFBC28D8D8
void _RESET_PED_INJURIES(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4F10",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_INJURIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_144be4400: component 0x15 (FUN_145049640) +0x20 -> +0x68 object gets FUN_141a44990(obj, FUN_142b81170(ped)); called with SET_ENTITY_HEALTH(GET_PED_MAX_HEALTH) and _RESET_PED_STAMINA"
}
```
