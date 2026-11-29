---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_CALLBACK

```c
// 0x5860304CCB943C5F
void _SET_INSTANCE_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8FDD0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate or 0) -> 145b6f980 (same shape as 0x2665); gamemodes registers new System.Delegate(this, func) and clears it with 0 on dispose, in the script that drives the instance pool DAT_14a922ec8 (0x82C5, 0x9EBF, 0xDC18); sorts before 0x82C5; link to instances is circumstantial"
}
```
