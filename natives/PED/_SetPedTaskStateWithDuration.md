---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_TASK_STATE_WITH_DURATION

```c
// 0x5014CBD0304182E2
void _SET_PED_TASK_STATE_WITH_DURATION(Entity p0, int p1, BOOL p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C18380",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_TASK_STATE_WITH_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int, bool, float seconds) -> 144c18420: walks the ped task tree (140d6b730, children +0x10.., count +0x68) for task type 0x163 and calls 1411c4bf0: state +0x290 = int (old kept in +0x294), bool in bit 2 of +0x2d1, end time +0x2d4 = now + seconds*1000 (0 when <= 0); scripts pass (9,1,1.5), (9,0,-1), (5,0,-1); task 0x163 unidentified"
}
```
