---
ns: TASK
aliases: ["TASK_PLANT_BOMB"]
confidence: rage.tools exe-behaviour-medium
---
## _TASK_PLAY_EVASIVE_ANIM_FROM_COORD

```c
// 0x77F8B2C300962D33
void _TASK_PLAY_EVASIVE_ANIM_FROM_COORD(Entity p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C7AD0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(ped, vector, int flags) -> FUN_1444e0830: task from pool DAT_14ab56668 (ctor FUN_1419beda0 with flags), threat coord at +0x160, script task 0x32, the same task the next handler (shipped TASK_EVASIVE_ANIM, 0xE43164F7, also 0x32) builds from a ped; motelambulance makes the player dive away from an offset point; TASK_EVASIVE_ANIM sorts out of place there (TASK_PLANE_MISSION < it < TASK_PUT_*), so th",
 "scripthook_vi_guess": "TASK_PLANT_BOMB",
 "scripthook_vi_confidence": "inferred-medium"
}
```
