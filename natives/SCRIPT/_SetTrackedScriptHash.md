---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_TRACKED_SCRIPT_HASH

```c
// 0x05FF605F3F8037EC
void _SET_TRACKED_SCRIPT_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A91500",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_TRACKED_SCRIPT_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 142b302f0: stores global 147bd67cc, read once at 142acb69a in the module of 0x2297's hash map; one caller passes a record's hash field; meaning unread; bracket _SET_SPORTS_PED_FLAG..SET_TRAIN_CRUISE_SPEED before 0x79C3"
}
```
