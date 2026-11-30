---
ns: MISC
confidence: rage.tools estimate low
---
## _INIT_MISSION_SETTING

```c
// 0x9E1672BF38BA217A
void _INIT_MISSION_SETTING(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E82630",
 "calls": 60,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_INIT_MISSION_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, int): 0x1433489d0 on the singleton 0x1417f9690 looks the hash up in its table and applies the int; scripts pass mission hashes with 0, or 1/2 after ACTIVATE_GOAL_CONTEXT; meaning unknown"
}
```
