---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _RACE_CLEAR_GLOBAL_RUBBER_BANDING

```c
// 0xFDDB022B453E91AD
void _RACE_CLEAR_GLOBAL_RUBBER_BANDING();
```

## Research
```json
{
 "rva": "0x04A8C830",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "VEHICLE::_RACE_CLEAR_GLOBAL_RUBBER_BANDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 142e50910: DAT_14a4bbf88 = 0 (and +0x8c); the flag 141807b50 reads next to the per-vehicle route table DAT_14a4b9c58; script: p1 == 0 ? this() : 0xF79B(a, b)"
}
```
