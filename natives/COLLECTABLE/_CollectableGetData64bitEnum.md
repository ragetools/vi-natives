---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_DATA_64BIT_ENUM

```c
// 0xBB71524C3F619DEF
BOOL _COLLECTABLE_GET_DATA_64BIT_ENUM(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCEE00",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_DATA_64BIT_ENUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item, attribute, &out) -> found: 143cea0f0 (143ce9ec0 item attribute), *out = 64-bit +0x10; shared.cs func_1A9495 checks Enum.IsDefined and falls back to category twin 0x2775; after _COLLECTABLE_GET_CATEGORY, before the array size getter"
}
```
