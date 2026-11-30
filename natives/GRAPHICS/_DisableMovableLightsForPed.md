---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _DISABLE_MOVABLE_LIGHTS_FOR_PED

```c
// 0xE9017602FFA7F6F6
void _DISABLE_MOVABLE_LIGHTS_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FE2C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_DISABLE_MOVABLE_LIGHTS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): type-3 entity required; removes every entry keyed by the ped handle from the script-light manager DAT_14a02d000 list +0x3C/+0x40 (FUN_1423601e0); 0xC696 adds it, a bool picks between them at the one call site"
}
```
