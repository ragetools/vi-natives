---
ns: DATABINDING
confidence: rage.tools exe-behaviour+list-medium
---
## DATABINDING_ADD_DATA_FLOAT

```c
// 0xC3856A76111FE6C8
unsigned int DATABINDING_ADD_DATA_FLOAT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BBED0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(container, name hash, float) -> entry; handler loads XMM2 with VMOVSS [arg+0x10] (float value) and calls 1444f90d0 on DAT_149e24970 like the INT/BOOL adders; RDR2 name, not taken, sorts between _DATABINDING_ADD_DATA_CONTAINER_FROM_PATH_BY_HASH and _DATABINDING_ADD_DATA_INT_BY_HASH; the GTA VI name may carry _BY_HASH like its neighbours"
}
```
