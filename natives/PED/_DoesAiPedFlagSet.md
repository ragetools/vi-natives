---
ns: PED
aliases: ["DISABLE_CINEMATIC_SLOW_MO_THIS_UPDATE"]
confidence: rage.tools estimate low
---
## _DOES_AI_PED_FLAG_SET

```c
// 0xDF8B1477D845EC92
BOOL _DOES_AI_PED_FLAG_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD01D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_DOES_AI_PED_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: CPed (0x94821659), component FUN_144edb7b0(ped+0x9c) (ped id type 3), returns byte +0x1a24; used in combat-state scripts (in combat and set -> state 2); bracket DETACH_CAM..DOES_CAM_EXIST leaves DOES_A*/DOES_B*; meaning of the flag not found",
 "scripthook_vi_guess": "DISABLE_CINEMATIC_SLOW_MO_THIS_UPDATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
