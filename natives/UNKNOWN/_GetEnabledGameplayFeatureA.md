---
ns: UNKNOWN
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
 "estimate": "UNKNOWN::_GET_ENABLED_GAMEPLAY_FEATURE_A",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: is the id object at [0x1478b27e0] registered in reason registry [0x14a02d008] (140450910); its setter is 0x576D3C5F2CD8CAE0 (140caca90, category 0xdb437ac6); gamemodes saves it as bit 2 and restores it; feature unknown, name only keeps the getter/setter pair and order"
}
```
