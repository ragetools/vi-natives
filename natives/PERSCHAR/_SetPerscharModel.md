---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _SET_PERSCHAR_MODEL

```c
// 0xB5A5A173743AAAFC
void _SET_PERSCHAR_MODEL(unsigned int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDADF0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar hash, 64-bit name hash): FUN_144bdfb80 looks the record up (FUN_144fcd1c0), checks the asset in the 64-bit registry FUN_1400bf810, then FUN_14285b6c0 writes record +8 = model, +0x10 = 0 and recurses over child records +0x130/+0x138; scripts pass (0xAE3B0DD3, 0xF096E6B4AAD30EC3 = \"cs_kyle\"); pairs with _GET_PERSCHAR_MODEL_NAME; sorts 0x98EC < x < _SET_PERSCHAR_OUTFIT"
}
```
