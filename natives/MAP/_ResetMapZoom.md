---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _RESET_MAP_ZOOM

```c
// 0x753BCCE42C0D4080
void _RESET_MAP_ZOOM();
```

## Research
```json
{
 "rva": "0x044C2540",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> FUN_1422de100 on the minimap manager DAT_1474fc260 (FUN_14178a960): byte +0x452 = 0; the only other writer of that byte is FUN_1422de0e0 (bits 1/2 and float +0x45c), called only by SET_RADAR_ZOOM_TO_DISTANCE's command, so this clears the zoom override; scripts call it in cleanup after SET_MINIMAP_HIDE_FOW(0); RESET_RADAR_ZOOM would not sort before RESET_MINIMAP_FOW"
}
```
