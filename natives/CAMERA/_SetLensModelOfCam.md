---
ns: CAMERA
aliases: ["_SET_LOOK_PROFILE_OF_CAM"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_LENS_MODEL_OF_CAM

```c
// 0xDFA4DD96B0DE810E
void _SET_LENS_MODEL_OF_CAM(Cam cam, Hash lensModelSet, Hash lensModel);
```

## Parameters
* **cam**:
* **lensModelSet**:
* **lensModel**:

## Research
```json
{
 "rva": "0x03CD76E0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Validates the cam in the script director, skips if cam+0x278 already holds (set,lens), looks up the lens-model set by hash (refcounted) and the lens in it, stores it at cam+0x278; scripts call it right after CREATE_CAMERA with Hash(\"default_lens_models\") and a lens hash. | adjudicated (new)"
}
```
