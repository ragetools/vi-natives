---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_SLOT_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_ICON

```c
// 0x7ED12AA35AEFA0C9
Any _GET_MANAGED_LIGHT_PRESET_ICON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500310",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_ICON",
 "estimate_confidence": "low",
 "estimate_evidence": "preset table +0x10 (stride 0x2C0) entry +0x8 (8 bytes); gamemodes passes it with 0xFBA9 (entry +0) to a texture-reference builder for the preset menu icon"
}
```
