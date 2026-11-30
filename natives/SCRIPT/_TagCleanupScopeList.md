---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_CLEANUP_SCOPE_LIST

```c
// 0x61E8027667A9FFC6
void _TAG_CLEANUP_SCOPE_LIST(Hash list, Hash scope, int flags);
```

## Parameters
* **list**:
* **scope**:
* **flags**:

## Research
```json
{
 "rva": "0x04465F80",
 "calls": 294,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "145c4ca00 -> 141e68090(mgr, list, scope, flags, no filter): runs the cleanup worker on each member of a list in the scope; filterless twin of _TAG_CLEANUP_SCOPE_LIST_WITH_FILTER. Scripts pass 7-byte flags with f_6 = 6 or 31.",
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145c4ca00 -> 141e68090(mgr, list, scope, flags, filter): runs the mode-1 worker 142a00f00 on each member of a typed list in the scope; scripts pass zeroed flags; follows the 0x83B0 wording; unchanged"
}
```
