---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_IS_ACTIVE

```c
// 0xD0D3FDB70A5FEE95
BOOL _CONDITION_IS_ACTIVE(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF7C0",
 "calls": 3702,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_IS_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: presence test in table 0x149df7a28 (same helper 0x1400fce80 the engine uses for data-driven gates); 3702 calls as if(!D0D3(h)) DB93({h}); noun unresolved"
}
```
