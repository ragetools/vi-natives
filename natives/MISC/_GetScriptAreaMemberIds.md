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
 "estimate_evidence": "confidence:low: (int id, &int array) -> 143c1ed00: record 1406ecc50(id) with flag +0x61 bit 2 and extension 0x69 (area-style list +0x24/+0x28) fills up to 64 ints through vfunc +0x28 into a new script array; story000 tests the array length; what the ids are is unknown"
}
```
