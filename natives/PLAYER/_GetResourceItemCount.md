---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RESOURCE_ITEM_COUNT

```c
// 0x96151F28F799DF19
int _GET_RESOURCE_ITEM_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045019D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RESOURCE_ITEM_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, key) -> int: FUN_144516910 = FUN_142b325d0(DAT_149e25738, a, b) record +4; shared.cs loops 0x1F92EB6E86D71533 and 0x7BD2 over it"
}
```
