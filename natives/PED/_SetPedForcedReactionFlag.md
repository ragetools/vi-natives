---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_FORCED_REACTION_FLAG

```c
// 0x3AC3AA15CAAC2F42
void _SET_PED_FORCED_REACTION_FLAG(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDB630",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_FORCED_REACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): one-way set of bit 0x20 at +0xe6d of ped component 0x25 (FUN_144fa1860); called right after APPLY_FORCE_TO_ENTITY_CENTER_OF_MASS and when a ped is killed; packet bracket unordered (SET_SCENARIO_PED_DENSITY_MULTIPLIER_THIS_FRAME and SET_CONTROL_SHAKE cannot both hold)"
}
```
