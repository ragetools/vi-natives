---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _RACE_SET_GLOBAL_RUBBER_BANDING

```c
// 0xF79B7B595908D70B
void _RACE_SET_GLOBAL_RUBBER_BANDING(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C870",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_RACE_SET_GLOBAL_RUBBER_BANDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float, float) -> 142e507f0: DAT_14a4bbf88 = 1, +0x90 = arg0, +0x8c = arg1, read back by 142e509f0/142e50a00 inside the loop over the 0x88-byte route/rubber-band entries (0xFC85 writes them); set/clear pair with 0xFDDB"
}
```
