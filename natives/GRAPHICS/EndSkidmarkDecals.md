---
ns: GRAPHICS
aliases: ["_END_SCRIPTED_SEQUENCE"]
confidence: rage.tools exe-behaviour+list
---
## END_SKIDMARK_DECALS

```c
// 0xFBAD8EC050374802
void END_SKIDMARK_DECALS();
```

## Research
```json
{
 "rva": "0x03C07FC0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "body identical to END_PETROL_TRAIL_DECALS (0x3c07f80, 0x40 below it): both call thunk 1439d2810, which clears trail state DAT_14ab839d8 that the trail start core 1439d2510 sets; GTA V's END_SKIDMARK_DECALS and END_PETROL_TRAIL_DECALS have the same body (end scripted trail); the one caller adds points with 0x4867B623E50FD1C3(pos, alpha) from a waypoint recording after start 0x08FF8E6019BAF963(3.0);"
}
```
