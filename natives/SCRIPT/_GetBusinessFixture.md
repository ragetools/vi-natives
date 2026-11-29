---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_BUSINESS_FIXTURE

```c
// 0x969E32AABA75C352
BOOL _GET_BUSINESS_FIXTURE(int p0, int p1, int p2, Entity p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04468E40",
 "calls": 24,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_BUSINESS_FIXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1417ac660(site, kind, index, vec, out object) -> bool on table DAT_14ab76980; the out object holds model f_8 and coords f_20 (script tests DOES_OBJECT_OF_TYPE_EXIST_AT_COORDS); paired with the count below; noun forced into GET_A..GET_I by the bracket"
}
```
