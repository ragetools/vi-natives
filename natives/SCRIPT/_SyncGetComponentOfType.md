---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_COMPONENT_OF_TYPE

```c
// 0xE39FA1BCB7FD8F66
BOOL _SYNC_GET_COMPONENT_OF_TYPE(int p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044653D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_COMPONENT_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, System.Type, &out) -> bool: 14447b2d0 resolves a script thread (144f61f00/144f61f30) and probes its map +0x248/+0x250 keyed by the Type pointer; the script casts the result to a class; placeholder in x12's SYNC_ family"
}
```
