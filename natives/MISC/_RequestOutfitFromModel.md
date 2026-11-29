---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_FROM_MODEL

```c
// 0xF5232E6708E87849
Any _REQUEST_OUTFIT_FROM_MODEL(Any p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8F5E0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(model hash, outfit hash, cancel token, caller line) -> Task: 140fb4c70(model) gives the model's outfit list (0x20-byte entries), the hash must be in it, key from 1427946f0(model, hash) (the key _REQUEST_OUTFIT_FROM_PED builds), queued by 143e987a0; native.cs calls it only when IS_MODEL_A_PED(model); sorts between FOR_PED_FROM_KIT and FROM_PED"
}
```
