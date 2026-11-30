---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _REFRESH_SCRIPT_INSTANCE_TIMER

```c
// 0xC602C2023F669712
void _REFRESH_SCRIPT_INSTANCE_TIMER(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CAA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_REFRESH_SCRIPT_INSTANCE_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "Pool DAT_14a922ec8 record +0x28 = toggle ? 0 : current time; the one caller passes 'far away or not visible' for a story instance each frame."
}
```
