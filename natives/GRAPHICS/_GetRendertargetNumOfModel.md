---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_RENDERTARGET_NUM_OF_MODEL

```c
// 0xBB2B5BD41887D70D
int _GET_RENDERTARGET_NUM_OF_MODEL(Hash model);
```

## Parameters
* **model**:

## Return value

## Research
```json
{
 "rva": "0x03C0C3F0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "14171f5b0 finds the model in table 0x1476611a8 (the one _GET_RENDERTARGET_HASH_OF_MODEL reads) and returns how many of its render-target slots (hash != 0 or flag set) are filled, 0..4. Scripts test > 0 on GET_ENTITY_MODEL. | adjudicated (A)"
}
```
