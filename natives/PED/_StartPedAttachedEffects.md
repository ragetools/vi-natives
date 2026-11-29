---
ns: PED
confidence: rage.tools estimate low
---
## _START_PED_ATTACHED_EFFECTS

```c
// 0x44AA727631184CF8
void _START_PED_ATTACHED_EFFECTS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDC310",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_START_PED_ATTACHED_EFFECTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): FUN_144bde840 -> ped component slot 0x49 (FUN_14528ee90, as 0x12D2) -> FUN_142dbe770 walks the component's entry list and calls FUN_141fdb3a0 per hash with a float from +0x138; called in plane stunt and crop-dusting scripts before _SET_PED_WETNESS calls; bracket SPAWNPOINTS_START_SEARCH < x < STOP_CONTROL_SHAKE (START_); what starts is a guess"
}
```
