---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_RESOURCE_GROUP_COUNT

```c
// 0xEA6D2F94BF0EA4A4
int _GET_RESOURCE_GROUP_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RESOURCE_GROUP_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key) -> int: FUN_144516960 queries registry DAT_149e25738 (FUN_14450db00) with FUN_142b322f0 and returns the count field; shared.cs loops 0x48C6960883FA7617(key, i, &out) over it; the registry content is unknown"
}
```
