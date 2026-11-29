---
ns: DATABINDING
confidence: rage.tools exe-behaviour-medium
---
## _DATABINDING_REGISTER_OBJECT

```c
// 0xA6F162820AC173A1
void _DATABINDING_REGISTER_OBJECT(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CCEE0",
 "calls": 102,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, object*) -> FUN_1459d4340 checks the object's type id (+0x18) in registry DAT_149e24db0, allocates a 0x4D8 binding (FUN_141cb7f30) under the hash and notifies the UI manager (FUN_141b18260); called after Method_1 as A6F1(0xCEB522BE, obj); handler sits after DATABINDING_READ_INT"
}
```
