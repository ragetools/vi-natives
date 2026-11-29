---
ns: ANIMSCENE
confidence: rage.tools exe-behaviour+list-signature-differs
---
## TAKE_OWNERSHIP_OF_ANIM_SCENE

```c
// 0x873F10C9063A3585
Any TAKE_OWNERSHIP_OF_ANIM_SCENE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF9C50",
 "calls": 167,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(name hash) -> AnimScene: 143158db0 reads the map shipped _REGISTER_ANIM_SCENE_BY_NAME (5856) fills and hands the scene to the calling script through 143164770, the binder CREATE_ANIM_SCENE (6E60) uses for the type names-types resolves as AnimScene; RDR2 name, free, the only anim-scene list name in STOP_SCRIPTED_PED_AMBIENT_SPEECH..TASK_BOARD_VEHICLE (TAKE_OWNERSHIP_OF_SYNCHRONIZED_SCENE is a GTA "
}
```
