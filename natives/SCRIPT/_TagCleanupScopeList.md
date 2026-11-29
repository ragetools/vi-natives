---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_LIST

```c
// 0x61E8027667A9FFC6
void _TAG_CLEANUP_SCOPE_LIST(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04465F80",
 "calls": 294,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145c4ca00 -> 141e68090(mgr, list, scope, flags, filter): runs the mode-1 worker 142a00f00 on each member of a typed list in the scope; scripts pass zeroed flags; follows the 0x83B0 wording; unchanged"
}
```
