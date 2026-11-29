---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_SET_CHILD_QUERY_PARAMS

```c
// 0xDBEAF62AAB3C57DD
BOOL _INVENTORY_SET_CHILD_QUERY_PARAMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B350",
 "calls": 45,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SET_CHILD_QUERY_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (queryIndex, scriptObject) -> bool: slot 0x1498f7370[index] (same table as 0x0F6E/0x3F09/0x9BD7), object type hash 0xB28E5FA5CA551F78 required, copies its +8/+0x10/+0x14 and 16 bytes at +0x18 into query +0x114/+0x118/+0x11c/+0x134; scripts call it before committing with 0x0F6E"
}
```
