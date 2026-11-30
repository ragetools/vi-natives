---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_PED

```c
// 0x30378601D0006082
BOOL _QUEUE_LAW_REPORT_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF77B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "bool 0 -> 14246a560(ped) report; bool 1 -> weapon-type report (144fd53c0/144fd5630) -> 140365c60 queue; called from a crime-type switch"
}
```
