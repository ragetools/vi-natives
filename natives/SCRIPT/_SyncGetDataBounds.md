---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_BOUNDS

```c
// 0x0CD6A57D5C8BD79E
BOOL _SYNC_GET_DATA_BOUNDS(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044655C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_BOUNDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &min, &max) -> bool: 14447b120; the script widens the two vectors by -10/+10 into a box; placeholder in the same family"
}
```
