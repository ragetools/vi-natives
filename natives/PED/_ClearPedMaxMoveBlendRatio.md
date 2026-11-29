---
ns: PED
confidence: rage.tools exe-behaviour
---
## _CLEAR_PED_MAX_MOVE_BLEND_RATIO

```c
// 0x213B0A1D34B279B2
void _CLEAR_PED_MAX_MOVE_BLEND_RATIO(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7EE0",
 "calls": 802,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "clears byte +0x14e8 of per-ped struct FUN_144d9f7c0; SET_PED_MAX_MOVE_BLEND_RATIO (FUN_144be0bd0) sets +0x14e8=1 and +0x14e0=ratio; scripts call SET_PED_MAX_MOVE_BLEND_RATIO(ped,1.0) else this; the min twin (+0x14e9) is 0xE15FC0E50D632A34 at 4bc8200"
}
```
