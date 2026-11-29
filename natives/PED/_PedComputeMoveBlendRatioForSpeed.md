---
ns: PED
aliases: ["_COMPUTE_PED_MOVE_BLEND_RATIO_FOR_MAX_SPEED"]
confidence: rage.tools estimate low
---
## _PED_COMPUTE_MOVE_BLEND_RATIO_FOR_SPEED

```c
// 0xF9862919B940D57E
float _PED_COMPUTE_MOVE_BLEND_RATIO_FOR_SPEED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD3050",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_PED_COMPUTE_MOVE_BLEND_RATIO_FOR_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float speed) -> FUN_144be6210 builds {speed, 5, 0.5} and FUN_144e2d5a0(&q, ped, &out, 2, 0) returns a float; scripts pass 2.0 and 3.0; earlier estimate _COMPUTE_PED_MOVE_BLEND_RATIO_FOR_MAX_SPEED moved under PED_ to sort after _PED_CLEAR_LOCO_MOTION"
}
```
