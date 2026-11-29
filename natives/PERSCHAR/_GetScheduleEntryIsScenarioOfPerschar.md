---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_SCHEDULE_ENTRY_IS_SCENARIO_OF_PERSCHAR

```c
// 0x11246020E3745561
BOOL _GET_SCHEDULE_ENTRY_IS_SCENARIO_OF_PERSCHAR(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCE730",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_SCHEDULE_ENTRY_IS_SCENARIO_OF_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar, index) -> schedule (+0x28 -> +0x48) entry[index] (< +0x74, list +0x78) +0x58 object tested against class 0x3EB43C60 (FUN_145309330); the same test picks the scenario-object branch in _GET_SCHEDULE_ENTRY_POSITION_OF_PERSCHAR; called with _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR; class name unresolved"
}
```
