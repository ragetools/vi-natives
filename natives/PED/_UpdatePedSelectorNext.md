---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_PED_SELECTOR_NEXT

```c
// 0x6ACBD6952CABDC9E
BOOL _UPDATE_PED_SELECTOR_NEXT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C17D60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_UPDATE_PED_SELECTOR_NEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: task 0x1CD (140a6c470), 14308fe60(task, 1) sets request bit 1 of task+0x130 when list A (14308ee60 with +0x25c) has >= 2 entries; scripts then reread 0x94DE index and 0xED52 count; 0x024B is the same call with 0 (bit 2); next vs previous is assumed from the 1/0"
}
```
