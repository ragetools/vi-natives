---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_TOP_PRIORITY_COMPOUND_STATE

```c
// 0x77949F0967B23000
void _SET_TOP_PRIORITY_COMPOUND_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16620",
 "calls": 123,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_TOP_PRIORITY_COMPOUND_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: compound state change refused when the current state's priority byte is higher; bracket SET_TIMECYCLE_MODIFIER_STRENGTH..SET_TRACKED_POINT_INFO admits no list name and the engine word is unknown"
}
```
