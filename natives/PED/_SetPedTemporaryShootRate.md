---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TEMPORARY_SHOOT_RATE

```c
// 0x8667064CC3AD657D
void _SET_PED_TEMPORARY_SHOOT_RATE(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD87A0",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TEMPORARY_SHOOT_RATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, int, int ms): 0x143cdce10 on component 0x2000f (0x1452da260) object +0x10a0, 0x1427862c0(obj, value*0.01, ms); 0x7C3F (_SET_PED_TEMPORARY_COMBAT_MODIFIER estimate) writes another field of the same +0x10a0 object with a timeout; scripts pass 500/6000 and 900/3000 next to infinite ammo clip and SET_PED_FIRING_PATTERN, the 0..1000 percent scale of SET_PED_SHOOT_RATE; field mean"
}
```
