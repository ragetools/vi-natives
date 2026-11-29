---
ns: PERSCHAR
confidence: rage.tools exe-behaviour
---
## _CLEAR_PERSCHAR_OUTFIT

```c
// 0x2D409706ACA59955
void _CLEAR_PERSCHAR_OUTFIT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC8720",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar info hash, outfit hash): FUN_144fcd1c0 perschar record, FUN_141b8b510 sets +0x14 to 0 when it equals the outfit and recurses into children +0x130/+0x138; scripts call it as if(_GET_PERSCHAR_OUTFIT(p)==o) X(p,o); sorts between CLEAR_PED_WETNESS and CLEAR_RAGDOLL_BLOCKING_FLAGS"
}
```
