---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_AFFLICTION

```c
// 0x6A46AA81E4012DFB
void _RESET_PED_AFFLICTION(Ped p0, BOOL p1);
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
 "estimate_evidence": "(ped,bool) -> 145e8eee0: drunkness component (shared with _SET/_RESET_PED_DRUNKNESS) slot (bool|0xC) of 0x150-byte level slots, vfunc +0x50 reset; scripts call it with 1 and 0 right after _RESET_PED_DRUNKNESS on the player"
}
```
