---
ns: SCRIPT
aliases: ["_SYNC_GET_DATA_ARRAY_BY_HASH"]
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_AS_PLACEMENT

```c
// 0xE88811CD02DE54CE
BOOL _SYNC_GET_DATA_AS_PLACEMENT(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465430",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_AS_PLACEMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, &out) -> bool: 14447b2c0 resolves the hash, then copies a 0x38-byte record (entries tagged 0x1D300ECB / 0x8D1235CF) to out; story000 reads coords (f_8..) and heading (f_20) from the result; placeholder"
}
```
