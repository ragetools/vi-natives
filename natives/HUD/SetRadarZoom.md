---
ns: HUD
confidence: rage.tools exe-behaviour+list-medium
---
## SET_RADAR_ZOOM

```c
// 0x43ACC5F135472E82
void SET_RADAR_ZOOM(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3B90",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> FUN_1422ddd80 on the minimap manager (FUN_14178a960): +0x4a0 = 1.0, then the hash is looked up in the sorted (hash, float) table +0x60/+0x68 and its float stored; scripts pass zoom ids 0x111BF7A4/0x3589012A right after _SET_RADAR_CONFIG_TYPE(\"country\"/\"city\"); GTA V and RDR2 name, sorts directly after SET_RADAR_CONFIG_TYPE, the level is a hash here; SET_RADAR_ZOOM_PRECISE and _TO_BLIP ta"
}
```
