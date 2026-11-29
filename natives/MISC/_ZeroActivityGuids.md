---
ns: MISC
confidence: rage.tools estimate low
---
## _ZERO_ACTIVITY_GUIDS

```c
// 0x28DE783E70651B27
void _ZERO_ACTIVITY_GUIDS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CDA0D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ZERO_ACTIVITY_GUIDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (activity hash): thunk 0x142b35870 finds the record in map 0x1492dff90/98 and clears it (0x142b331a0), the first step of BAF8; scripts call it before 16BD to replace the set; follows 0x79E9 so it must sort after WORLD_STATE_SCRIPT_CAN_REQUEST; placeholder verb"
}
```
