---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_OUTFIT_FROM_PED

```c
// 0x0D705C30D6E46F42
Any _REQUEST_OUTFIT_FROM_PED(Entity p0, int p1, Any p2, int p3);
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
 "rva": "0x03E8F640",
 "calls": 18,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(ped, outfit hash default 0x31979DC0, cancel token, caller line) -> Task: FUN_143e986c0 resolves CPed, builds a 12-byte outfit key FUN_1427946f0(model +0x20/+0x60, hash), appends the appearance component 7 layers (FUN_1450a16e0 +0x154/+0x300 via FUN_143997e50), then FUN_143e987a0 queues it under lock 0x1498f77a8 / map 0x1498f77c8 (beside the outfit handle sentinel DAT_1498f7828) and returns a Task"
}
```
