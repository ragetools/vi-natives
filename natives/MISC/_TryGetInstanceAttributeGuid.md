---
ns: MISC
aliases: ["TRY_GET_PLAYER_DATA_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_GUID

```c
// 0xD4A05A2A942363DA
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_GUID(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509710",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_INSTANCE_ATTRIBUTE_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x80, 16-byte value; script Method_12 falls back to Guid.Empty. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
