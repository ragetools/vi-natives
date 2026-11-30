---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_DEACTIVATE_BY_HANDLE

```c
// 0xB82973D8CEC7B558
BOOL _CONDITION_DEACTIVATE_BY_HANDLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF640",
 "calls": 38,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_DEACTIVATE_BY_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates the handle against slot table 0x149df79f8 (generation at +6), unlinks it from active hash set 0x149df7a28 and frees it; returns whether the slot was valid. Scripts pass a stored worldevents global then clear it."
}
```
