---
ns: MISC
aliases: ["_FIND_ALL_SCRIPT_AREAS_OF_TYPE"]
confidence: rage.tools estimate low
---
## _FIND_ALL_SCRIPT_AREAS_WITH_SPAWN_POINTS

```c
// 0xDF64CD687F057374
Hash _FIND_ALL_SCRIPT_AREAS_WITH_SPAWN_POINTS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C18E50",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_FIND_ALL_SCRIPT_AREAS_WITH_SPAWN_POINTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Walks registry kind 0x93 (the spawn-point extension that 0x0915 counts), copies area ids into a new script array, returns the count; callers loop the ids with 0x0915/0xF450."
}
```
