---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_REQUEST_WITH_FILTER

```c
// 0x3DB3E6ECD04CD1B6
void _TAG_CLEANUP_SCOPE_REQUEST_WITH_FILTER(int p0, int p1, Any p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04466030",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_REQUEST_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scope, 7-byte flags, 4-cell filter) -> 1444788d0: builds the std::function filter (144478460/600/6d0, as 0xF656) and calls 142a19690 with the caller's flags unchanged, without adding the scope to the active list as _TAG_ACTIVATE_SCOPE does; X_WITH_FILTER before X (0x5DC9)"
}
```
