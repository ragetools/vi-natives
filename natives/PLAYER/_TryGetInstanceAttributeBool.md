---
ns: PLAYER
aliases: ["TRY_GET_PLAYER_DATA_ENUM"]
confidence: rage.tools estimate low
---
## _TRY_GET_INSTANCE_ATTRIBUTE_BOOL

```c
// 0x6A6B0A7AC35D2D29
BOOL _TRY_GET_INSTANCE_ATTRIBUTE_BOOL(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04509650",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_TRY_GET_INSTANCE_ATTRIBUTE_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "Store 0x149e25720 (+0x180): binary search by attribute key, then by 64-bit id (idHigh<<32|idLow), in the typed table at +0x50, byte value; script Method_9 returns it or the default. One of 7 typed twins; type suffix inferred from width and default, order kept."
}
```
