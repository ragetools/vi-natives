---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_IS_ON

```c
// 0xC9FF06A12F33D1D1
BOOL _GET_MOVABLE_LIGHT_IS_ON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500200",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_IS_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index) -> bool: item +0x41; gamemodes tests it with 0xA5D62948F380AB65 before editing"
}
```
