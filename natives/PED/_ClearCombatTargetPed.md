---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_COMBAT_TARGET_PED

```c
// 0xAB23D30A68850FA4
void _CLEAR_COMBAT_TARGET_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7850",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_COMBAT_TARGET_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (ped) -> FUN_144beec30: component FUN_1407ba8d0 +8 -> FUN_1439a7570 -> component FUN_1454dcdb0 -> FUN_1437eb8a0; one program (gangescape) calls it when a stored id changes; after 0xBE80, before CLEAR_FACIAL_IDLE_ANIM_OVERRIDE; meaning not read"
}
```
