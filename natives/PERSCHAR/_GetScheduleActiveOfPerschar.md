---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_SCHEDULE_ACTIVE_OF_PERSCHAR

```c
// 0x50D6F38557EDF141
BOOL _GET_SCHEDULE_ACTIVE_OF_PERSCHAR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE5F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_SCHEDULE_ACTIVE_OF_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> true when the perschar exists and FUN_145307fe0 is false (no script schedule at info +0x120 and FUN_144fdeb10 false), the same gate _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR and _GET_SCHEDULE_ENTRY_POSITION_OF_PERSCHAR use; scripts call it before those two"
}
```
