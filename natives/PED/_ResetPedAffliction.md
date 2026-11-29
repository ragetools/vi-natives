---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_AFFLICTION

```c
// 0x6A46AA81E4012DFB
void _RESET_PED_AFFLICTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4BF0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_AFFLICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> 145e8eee0: component 0x2D (140512920) slot (bool|0xC) of 0x150-byte level slots, vfunc +0x50 (reset); slot 10 is drunkness (_RESET_PED_DRUNKNESS 14143f130 writes slot 0xA), 0x4BAA sets slots 12/13 (0..1 clamp, 14123a7a0); scripts call (ped,1) and (ped,0) right after _RESET_PED_DRUNKNESS; must sort RESET_PED_A.. (< 0x17E2 < BRAWLING); noun guessed"
}
```
