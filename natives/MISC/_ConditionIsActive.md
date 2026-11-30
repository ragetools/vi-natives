---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_IS_ACTIVE

```c
// 0xD0D3FDB70A5FEE95
BOOL _CONDITION_IS_ACTIVE(Hash p0);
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
 "estimate_evidence": "Presence test of the hash in active set 0x149df7a28 (via the data-gate helper 0x1400fce80); 3702 calls, typically if(!D0D3(h)) DB93({h})."
}
```
