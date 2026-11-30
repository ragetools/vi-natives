---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ENABLED_GAMEPLAY_FEATURE_C

```c
// 0xD095E8D9E0EB8FBE
BOOL _GET_ENABLED_GAMEPLAY_FEATURE_C();
```

## Return value

## Research
```json
{
 "rva": "0x0445DD90",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_ENABLED_GAMEPLAY_FEATURE_C",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bool: same registry test for id [1478b27e8]; setter 0xA53751F6; gamemodes saves it as bit 4; getter order matches setter order; feature unknown"
}
```
