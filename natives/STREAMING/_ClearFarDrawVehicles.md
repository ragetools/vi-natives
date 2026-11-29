---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_FAR_DRAW_VEHICLES

```c
// 0x11563E280405C143
void _CLEAR_FAR_DRAW_VEHICLES();
```

## Research
```json
{
 "rva": "0x03CCE270",
 "calls": 33,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "thunk 1441f8ea0: settings singleton 14510c780 +0xdc = 0, the override flag SET_FAR_DRAW_VEHICLES (0x7117, 1441f8e80) sets beside its bool at +0xdb; the next handler 0x94C7 (shipped ASSISTED_MOVEMENT_FLUSH_ROUTE) clears +0xd0, the flag SET_FOLLOW_PED_CAM_VIEW_MODE sets; scripts call 11563() then 94C7() in cleanups; sorts CLEAR_DOOR_FLAGS_REQUEST < CLEAR_F < CLEAR_PED_COMBAT_STYLE_MOD"
}
```
