---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ENABLE_MOVABLE_LIGHTS_FOR_PED

```c
// 0xC69645F312B47851
void _ENABLE_MOVABLE_LIGHTS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FE6B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_ENABLE_MOVABLE_LIGHTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): type-3 entity required; unless already present, FUN_14235fe60 builds a 0x90-byte entry and appends it to the script-light manager DAT_14a02d000 ped list +0x3C/+0x40; inverse of 0xE901 at the same call site"
}
```
