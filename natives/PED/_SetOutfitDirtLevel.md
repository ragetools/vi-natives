---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OUTFIT_DIRT_LEVEL

```c
// 0x93CA7214A2F6FBF2
void _SET_OUTFIT_DIRT_LEVEL(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7530",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_OUTFIT_DIRT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): component FUN_144f12500 +0x97c = clamp(v,0,1); the same component's +0x970/+0x974 are blended by 0x10128; grooming scripts set 0 after CLEAR_PED_BLOOD_DAMAGE/CLEAR_PED_ENV_DIRT and 0.5 at a mission start; between SET_MAX_* and SET_OVERRIDE_* estimates"
}
```
