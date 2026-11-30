---
ns: MISC
confidence: rage.tools estimate low
---
## _START_TRACKING_ACTIVITY

```c
// 0x0F64267B5E4B98B2
void _START_TRACKING_ACTIVITY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9190",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_START_TRACKING_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): 0x142b33ed0 checks the hash exists in map 0x1492dff80 and, if not yet in 0x1492dff90, creates its 0x50-byte record; scripts call it when !0x42123B112A826BCC(hash), before BAF8/16BD."
}
```
