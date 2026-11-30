---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_SELECTED"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_COUNT

```c
// 0x93E605BB2CA1AE3F
Hash _GET_MANAGED_LIGHT_PRESET_COUNT();
```

## Return value

## Research
```json
{
 "rva": "0x045002C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517750 returns the u16 DAT_14a02d000+0x18, the count of the preset array whose pointer is +0x10; gamemodes reads it when building the preset list (UI entry 39)"
}
```
