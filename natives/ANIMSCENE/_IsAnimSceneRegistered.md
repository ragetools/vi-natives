---
ns: ANIMSCENE
confidence: rage.tools exe-behaviour-medium
---
## _IS_ANIM_SCENE_REGISTERED

```c
// 0x900CAA52D9109732
BOOL _IS_ANIM_SCENE_REGISTERED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF52F0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144c07980: anim-scene precondition 141d7b380, then 143158f80 = hash present in the map at 0x148002eb8, the same test _REGISTER_ANIM_SCENE_BY_NAME (144c04ad0) runs; scripts call TAKE_OWNERSHIP_OF_ANIM_SCENE(hash) when it returns true"
}
```
