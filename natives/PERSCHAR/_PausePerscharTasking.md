---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PAUSE_PERSCHAR_TASKING

```c
// 0x418F643703392472
void _PAUSE_PERSCHAR_TASKING(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2C80",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_PAUSE_PERSCHAR_TASKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> FUN_140445600 -> FUN_14589d530(+0x48, +0x50, 0) -> FUN_1428553b0 on every child; used at cleanup as the alternative to _FORCE_DESPAWN_PERSCHAR; the operation on the children is not identified"
}
```
