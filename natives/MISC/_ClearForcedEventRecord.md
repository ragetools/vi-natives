---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_EVENT_RECORD

```c
// 0x060375BA5678B755
void _CLEAR_FORCED_EVENT_RECORD(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445C810",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FORCED_EVENT_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id): 142e01760 finds the id in the map DAT_14ab76ba8 and erases it (1422a6420); called in a loop after 0xD9EAEE48(id) and 0xABADDE9E(id, struct); bracket CLEAR_FOCUS..CLEAR_HD_AREA"
}
```
