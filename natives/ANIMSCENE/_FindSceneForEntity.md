---
ns: ANIMSCENE
confidence: rage.tools exe-behaviour-medium
---
## _FIND_SCENE_FOR_ENTITY

```c
// 0x9537FF710F2109A1
Any _FIND_SCENE_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF3A70",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> AnimScene handle: FUN_143162eb0 looks the entity up in the scene table DAT_1480044b8 (or via FUN_143158710 +0x60) and FUN_144bfd530 wraps it as a script object; callers use the result as type_C4C00828E4029999 = AnimScene (Method_28); must sort above _FIND_ENTITY_RADIO_SONG_TEXT and below FORCE_, so ANIM_SCENE cannot lead"
}
```
