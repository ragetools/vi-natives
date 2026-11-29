---
ns: TASK
confidence: rage.tools estimate low
---
## _KEEP_PED_TASK

```c
// 0xB6B00B5C2A0CCECA
void _KEEP_PED_TASK(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C1090",
 "calls": 237,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_KEEP_PED_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f37a0(ped, bool): same task type 0xDE as 7CB0, writes the bool to task+0x1C0; scripts clear it within 2-5 m of the player together with decorator bit 16; task unidentified"
}
```
