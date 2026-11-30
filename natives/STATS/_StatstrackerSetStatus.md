---
ns: STATS
aliases: ["_STATUS_SET_ACTIVE"]
confidence: rage.tools estimate low
---
## _STATSTRACKER_SET_STATUS

```c
// 0xB42B7EB3D84B4BCD
void _STATSTRACKER_SET_STATUS(int p0, BOOL p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464E20",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STATSTRACKER_SET_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "14447bdc0 accepts only hash 0xBD879435, 0x36797AA3 or 0, then posts (hash, enable && hash != 0) via 141bf2290; shared.cs calls (hash, 1, p0->f_138) and (0, 0, -1) beside the level code of 0xA515"
}
```
