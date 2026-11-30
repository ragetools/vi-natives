---
ns: GRAPHICS
aliases: ["_GET_LIGHT_PRESET_NAME"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_PRESET_TITLE

```c
// 0x8869149D210074DD
int _GET_MANAGED_LIGHT_PRESET_TITLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045004A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_PRESET_TITLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517660: preset entry +4 u32; gamemodes builds HUD._CREATE_LOCALIZED_TEXT from it when non-zero, so a text label hash"
}
```
