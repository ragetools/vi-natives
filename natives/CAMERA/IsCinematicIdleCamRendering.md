---
ns: CAMERA
aliases: ["IS_CINEMATIC_FIRST_PERSON_VEHICLE_INTERIOR_CAM_RENDERING"]
confidence: rage.tools exe-behaviour+list-medium
---
## IS_CINEMATIC_IDLE_CAM_RENDERING

```c
// 0x7A1B32DF74B52D9A
BOOL IS_CINEMATIC_IDLE_CAM_RENDERING();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3DC0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Vfunc +0x28 of the cinematic interface 144e76200, the one whose +0x18 is IS_CINEMATIC_CAM_RENDERING (both read director 0x1498c1478 byte +0x3f6 bit 0); +0x28 adds a sub-mode test (+0x3f7, flags 0x60). In 0x947D... the script sets its flag when this turns true and clears it only once the player ped is no longer still (IS_PED_STILL false or vehicle speed nonzero), which is how the idle camera ends; ",
 "scripthook_vi_guess": "IS_CINEMATIC_FIRST_PERSON_VEHICLE_INTERIOR_CAM_RENDERING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
