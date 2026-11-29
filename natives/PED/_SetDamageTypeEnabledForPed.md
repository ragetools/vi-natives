---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_ENABLED_FOR_PED

```c
// 0x2C5522121E4C41F8
void _SET_DAMAGE_TYPE_ENABLED_FOR_PED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD61E0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_ENABLED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, damage type < 19, bool) -> 144be36b0: damage-modifier record (144bdd5b0 creates it) 143ba4380 sets bit 0 of the per-type byte +0xE8 (stride 12; float modifier +0xE0 is what _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE writes); 0xE257 sets bit 1 with the same args and 0x93FD clears bit 2; follows _SET_DAMAGE_MODIFIER_FOR_WEAPON; bit meaning unknown"
}
```
