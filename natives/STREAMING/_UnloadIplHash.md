---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _UNLOAD_IPL_HASH

```c
// 0x7719EC1FF42C12B8
void _UNLOAD_IPL_HASH(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04468B60",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(64-bit ipl hash); calls thunk 14446bf60 = 1423d72a0(hash, 3), exactly what REMOVE_IPL_HASH (0x4BFEB469A5C1A308, via 14446bf50 -> JMP 14446bf60) runs; script passes 0xC979FEAE263855AC then REQUEST_IPL_HASH on it; unordered bracket (TERMINATE_THREAD > DOES_ANIM_DICT_EXIST) so it ends the T run: U... chosen; verb is a guess, behaviour is certain"
}
```
