---
ns: PED
confidence: rage.tools estimate low
---
## _SET_KNOCKOUT_INJURY_FLAG

```c
// 0x01FA1D628C520E9D
void _SET_KNOCKOUT_INJURY_FLAG(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD73D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_KNOCKOUT_INJURY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, bool create) -> 144be2880: injury component 0x15 +0x14 bit 28 = bool, adding the component (14052a0c0 id 0x15) when create, else deferring through a queued callback; farmhouseemergency sets (ped,1,1) right before TASK_KNOCKED_OUT; word forced between 0xB6F2 and 0xDAF0"
}
```
