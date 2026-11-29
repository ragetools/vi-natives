---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_MELEE_STATE

```c
// 0xF2E666008D26ABD8
void _CLEAR_PED_MELEE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8190",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_MELEE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144bee500: component 144eda700 (0x2002a, the melee/target flag sets) int +0xf86c = 0; arcadegamesurvivor calls it first in a cleanup with the melee and target action flag clears; bracket after 0xCF58 (CLEAR_PED_MELEE_RESPONSE) and before _CLEAR_PED_MIN_MOVE_BLEND_RATIO"
}
```
