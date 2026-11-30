---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ENABLED_GAMEPLAY_FEATURE_A

```c
// 0xF4F166391FF105CB
BOOL _GET_ENABLED_GAMEPLAY_FEATURE_A();
```

## Return value

## Research
```json
{
 "rva": "0x0445DCF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_ENABLED_GAMEPLAY_FEATURE_A",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bool: is the id at [1478b27e0] listed in the reason registry [14a02d008] (0xc-stride list, locked); setter 0x576D3C5F; gamemodes saves it as bit 2 with 6803/D095; feature unknown"
}
```
