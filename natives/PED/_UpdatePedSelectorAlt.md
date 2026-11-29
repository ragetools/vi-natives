---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_PED_SELECTOR_ALT

```c
// 0x53FA6326711A0183
BOOL _UPDATE_PED_SELECTOR_ALT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C17CF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_UPDATE_PED_SELECTOR_ALT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> bool: ped task tree (144da10f0 +0x650) task type 0x1CD (140a6c470), 14308fed0 sets request bit 3 (bool true) or 4 of task+0x130 when list B (14308ef70) has >= 2 entries; scripts step list B with 1/0 then reread 0x19A0 index and 0x82ED count; same task as 0x6ACB/0x024B"
}
```
