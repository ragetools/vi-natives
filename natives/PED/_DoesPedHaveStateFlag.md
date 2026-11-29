---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_PED_HAVE_STATE_FLAG

```c
// 0x6A8C223DC7097FB8
BOOL _DOES_PED_HAVE_STATE_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445D340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_DOES_PED_HAVE_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, index <= 0x18) -> bool: 141490fd0 resolves, then a per-index test; one call with 8; sorts before _DOES_SCENARIO_GROUP_EXIST_HASH"
}
```
