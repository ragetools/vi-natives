---
ns: STATS
confidence: rage.tools estimate low
---
## _GET_PACKED_STAT_TYPE_3_CODE

```c
// 0x2942C9D941FA1070
int _GET_PACKED_STAT_TYPE_3_CODE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD29D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "STATS::_GET_PACKED_STAT_TYPE_3_CODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Third sibling of GET_PACKED_STAT_BOOL_CODE/INT_CODE: same search over index DAT_1492dfb80+0x68 returning the member whose record matches the character; shared.cs switch uses BOOL for 1, INT for 2, this for 3."
}
```
