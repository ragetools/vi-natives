---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_WETNESS_FADE_TARGET

```c
// 0xFD9C071918446FC4
void _SET_PED_WETNESS_FADE_TARGET(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDABB0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_WETNESS_FADE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float): wetness component FUN_144e726b0 +0x3a4 only, one of the three fields _SET_PED_WETNESS_AMOUNT writes together (+0x3a0/+0x3a4/+0x3ac); set to 0 / 0.2 with 0x93CA/0xF035; the bracket forces SET_PED_WETNESS_[F-H]; which wetness value +0x3a4 holds is not established"
}
```
