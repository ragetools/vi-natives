---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_AREA_MEMBER_IDS

```c
// 0xB2F58CB4F6B65D3B
void _GET_SCRIPT_AREA_MEMBER_IDS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C19940",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_GET_SCRIPT_AREA_MEMBER_IDS",
 "estimate_confidence": "low",
 "estimate_evidence": "Record (shared lookup with _HAS_MAP_STATE_PENDING_CHANGE) with extension 0x69: fills up to 64 ints into a new script array; scripts iterate the ids."
}
```
