---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_PED_SELECTOR_PREVIOUS

```c
// 0x024B350665F335D4
BOOL _UPDATE_PED_SELECTOR_PREVIOUS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C17E40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_UPDATE_PED_SELECTOR_PREVIOUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: task 0x1CD (140a6c470), 14308fe60(task, 0) sets request bit 2 of task+0x130 when list A has >= 2 entries; mirror of 0x6ACB (which passes 1); scripts then reread 0x94DE/0xED52"
}
```
