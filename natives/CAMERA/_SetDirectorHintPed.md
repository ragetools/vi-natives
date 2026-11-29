---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_DIRECTOR_HINT_PED

```c
// 0x86627FEF930149FE
void _SET_DIRECTOR_HINT_PED(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6BB0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_DIRECTOR_HINT_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, ped) -> void: 144210b60 on the gameplay camera director (145073c10) writes u16 +0xbfc and tracks the ped at +0xc00; every site is if IS_GAMEPLAY_HINT_ACTIVE (+0xbfa) then this(0, null); sorts between 0xC3A4 and _SET_DOOR_FLAG"
}
```
