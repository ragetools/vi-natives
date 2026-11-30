---
ns: MISC
aliases: ["_SET_STATE_OF_CONTENT_LOCATION"]
confidence: rage.tools estimate low
---
## _SET_POI_FLAG

```c
// 0xF7049FB4CE6EA969
void _SET_POI_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8A00",
 "calls": 267,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_POI_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, flag index): finds the 0xD0 entry of content-location table 0x149e25070 and sets flag n (0 = enabled path of 0x4800, 1 = unavailable path of 0x4FE6); scripts pass 8/10 and C663 (_CLEAR_LOCATION_FLAG) clears the same index. POI noun forced by window."
}
```
