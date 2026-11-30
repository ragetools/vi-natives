---
ns: GRAPHICS
aliases: ["_GET_LIGHT_PRESET_MENU_ICON"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_TEXTURE_DICT

```c
// 0xFBA93D8672D24441
int _GET_MANAGED_LIGHT_PRESET_TEXTURE_DICT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500430",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_TEXTURE_DICT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517690: preset entry +0 u32; gamemodes passes it as the first half of a two-part texture reference with 0x7ED1 (entry +8) for the preset menu item"
}
```
