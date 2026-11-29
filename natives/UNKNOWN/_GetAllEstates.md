---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_ALL_ESTATES

```c
// 0xB735284B7A23BA3C
Any _GET_ALL_ESTATES(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445DA50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_ALL_ESTATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (kind & 0x1f, bool) -> script u32 array via thread service 0xfb9ed3d410edb0d9 and 142b23ac0 (estate code); scripts call (0,0) and pass each hash to _GET_ESTATE_OWNER_CHARACTERS and to the acquire-cost lookups; noun follows the 53C4/AEC2 family (guessed)"
}
```
