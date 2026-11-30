---
ns: PED
confidence: rage.tools estimate low
---
## _SET_OUTFIT_DIRT_LEVEL

```c
// 0x93CA7214A2F6FBF2
void _SET_OUTFIT_DIRT_LEVEL(Ped p0, float p1);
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
 "estimate_evidence": "(ped,float): FUN_144be2760 writes clamp(v,0,1) to +0x97c of ped component FUN_144f12500 (the blood/decoration component); grooming/wake-up scripts set 0 or 0.5 together with 0xF035/0xFD9C after a wash. Noun guessed."
}
```
