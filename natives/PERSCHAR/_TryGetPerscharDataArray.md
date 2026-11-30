---
ns: PERSCHAR
aliases: ["TRY_GET_INVENTORY_ITEM_COUNT"]
confidence: rage.tools estimate low
---
## _TRY_GET_PERSCHAR_DATA_ARRAY

```c
// 0xBC924BC5DB36A6E2
Any _TRY_GET_PERSCHAR_DATA_ARRAY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BFA3D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_TRY_GET_PERSCHAR_DATA_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, int) -> array: 142f738f0 looks the pair up in the same map as BA3C/9BD6, then builds a script array from the entries, switching on each entry's type; shared.cs stores the result in an array field; noun guessed"
}
```
