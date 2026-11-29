---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_LIGHT_PRESET_MENU_ICON

```c
// 0xFBA93D8672D24441
int _GET_LIGHT_PRESET_MENU_ICON(int p0);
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
 "estimate": "PLAYER::_GET_LIGHT_PRESET_MENU_ICON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (preset u8) -> int: FUN_144517690 = light preset table entry +0; gamemodes passes it with 0x7ED12AA35AEFA0C9(preset) to headerdata.func_13F1A9 (a two-hash texture reference) for UI slot 39, so it looks like the preset icon dictionary; sorts between the preset max-intensity and name getters"
}
```
