---
ns: PED
aliases: ["SET_FORCE_FOOTSTEP_UPDATE", "_FORCE_ALERTNESS"]
confidence: rage.tools estimate low
---
## _FORCE_ACTIVATE_PED_TRACKING_MODE

```c
// 0x8132D53686975CF3
void _FORCE_ACTIVATE_PED_TRACKING_MODE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC9E20",
 "calls": 115,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_FORCE_ACTIVATE_PED_TRACKING_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "if ped not in injured config (FUN_141bbb550) sets it up (FUN_142b82f30); adds damage component 0x15 if missing, writes toggle to +0x20 ->+0x128; same comp holds body-part armour; scripts set 1 when hostile, 0 on reset",
 "scripthook_vi_guess": "SET_FORCE_FOOTSTEP_UPDATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
