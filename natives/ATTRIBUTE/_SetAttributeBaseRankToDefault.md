---
ns: ATTRIBUTE
confidence: rage.tools exe-behaviour-medium
---
## _SET_ATTRIBUTE_BASE_RANK_TO_DEFAULT

```c
// 0x89BDC75BE9528797
void _SET_ATTRIBUTE_BASE_RANK_TO_DEFAULT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF8580",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, attribute index) -> 145a6b430: default from 145a6b460 (1458fb4b0(ped) vfunc +0x10) -> 1418af5e0(ped, index, value), the core SET_ATTRIBUTE_BASE_RANK (144c03ee0) calls with a script rank; X_SUFFIX sorts just before SET_ATTRIBUTE_BASE_RANK; scripts pass index 24 for perschar peds"
}
```
