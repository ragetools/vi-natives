---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_DIRECTOR_HINT_PED

```c
// 0x86627FEF930149FE
void _SET_DIRECTOR_HINT_PED(int p0, Ped p1);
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
 "estimate_evidence": "On the gameplay camera director (145073c10) writes u16 +0xbfc and swaps the tracked ped ref at +0xc08; every site calls it (0, null) when IS_GAMEPLAY_HINT_ACTIVE."
}
```
