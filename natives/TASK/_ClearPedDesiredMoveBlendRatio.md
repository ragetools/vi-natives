---
ns: TASK
confidence: rage.tools exe-behaviour
---
## _CLEAR_PED_DESIRED_MOVE_BLEND_RATIO

```c
// 0xE0B32438927A18FF
void _CLEAR_PED_DESIRED_MOVE_BLEND_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD390",
 "calls": 74,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1444f76e0(ped): FUN_144dd79f0(+0x9C) -> FUN_140a69640 -> word +0x2741 = 0; SET_PED_DESIRED_MOVE_BLEND_RATIO's helper FUN_1444edb50 (only caller its handler 0x1444c3900) writes the same word 0x0101 on the same object; scripts call it right after _CLEAR_PED_MAX_MOVE_BLEND_RATIO; sorts CLEAR_PAUSEMAP_COORDS < it < CLEAR_PED_SECONDARY_TASK"
}
```
