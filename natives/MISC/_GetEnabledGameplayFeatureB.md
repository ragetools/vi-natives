---
ns: MISC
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
 "estimate": "MISC::_GET_ENABLED_GAMEPLAY_FEATURE_B",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bool: same registry test for id [1478b27d8]; setter 0xC23D59A3; gamemodes saves it as bit 1; feature unknown"
}
```
