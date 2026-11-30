---
ns: MISC
confidence: rage.tools estimate low
---
## _ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE

```c
// 0xB55A9FF9567B7181
BOOL _ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C05920",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_ARE_ALL_COMPOUND_ACTIVITIES_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound) -> bool: activity count (+0xb8) is nonzero and the number of activities whose count reached their target equals it. Scripts feed it to _SET_STATE_FLAG_OF_COMPOUND(p1, 11, ...) and advance a stage on true."
}
```
