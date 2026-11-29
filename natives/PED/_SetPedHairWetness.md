---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_HAIR_WETNESS

```c
// 0x10128FD6A87EE4A5
void _SET_PED_HAIR_WETNESS(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9040",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_HAIR_WETNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): component FUN_144f12500 (the one 0x93CA writes +0x97c); FUN_145e8ed30 applies the value through FUN_1406cf5d0/FUN_1406cf720, blending +0x970/+0x974; set to 0 after a wash and 0.5 at a mission start; between 0x1CE3 and _SET_PED_HEADSHOT_DAMAGE_MULTIPLIER; hair wetness is the earlier estimate, not shown"
}
```
