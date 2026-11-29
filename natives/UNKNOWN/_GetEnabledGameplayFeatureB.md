---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_ENABLED_GAMEPLAY_FEATURE_B

```c
// 0x6803B06A9E424E19
BOOL _GET_ENABLED_GAMEPLAY_FEATURE_B();
```

## Return value

## Research
```json
{
 "rva": "0x0445DD40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_ENABLED_GAMEPLAY_FEATURE_B",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool for [0x1478b27d8] (category 0xa9fee6fc); setter 0xC23D59A3EE379366 (140caca30), which gamemodes clears while the player fights (shared.func_3B4A4C) or goal context 0xAD641BB6 runs; saved as bit 1; feature unknown"
}
```
