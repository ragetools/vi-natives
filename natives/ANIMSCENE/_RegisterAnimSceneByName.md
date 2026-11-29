---
ns: ANIMSCENE
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_ANIM_SCENE_BY_NAME

```c
// 0x5856A33AB305C4EB
void _REGISTER_ANIM_SCENE_BY_NAME(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF79F0",
 "calls": 177,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, AnimScene): if FUN_143158f80(hash) finds no entry, FUN_143158970 inserts hash->scene in a locked global map; callers create the scene under the same name hash (0x6E60C14FB1196778(hash,...)), fill it with type_C4C00828E4029999 (AnimScene) Method_56, then register it; 0x873F10C9063A3585 reads the map back, 0x900CAA52D9109732 tests it"
}
```
