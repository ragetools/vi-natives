---
ns: HUD
confidence: rage.tools estimate low
---
## _GET_STORED_MESSAGE_COUNT

```c
// 0xF5680C120E9A5A0A
Hash _GET_STORED_MESSAGE_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BF610",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_GET_STORED_MESSAGE_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4f00(type): per-type counters +8+4*type of the 100-entry message ring DAT_149e24dc8 (types 0 and 5 raw, others plus +0x1c); gamemodes clamps a range by it before 0x6F0B fetches the entries."
}
```
