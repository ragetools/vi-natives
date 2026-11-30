---
ns: SCRIPT
aliases: ["_GET_BUSINESS_FIXTURE"]
confidence: rage.tools estimate low
---
## _GET_ENTITY_FIXTURE_TRANSFORM

```c
// 0x969E32AABA75C352
BOOL _GET_ENTITY_FIXTURE_TRANSFORM(int p0, int p1, int p2, Entity p3, Any p4);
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
 "estimate": "SCRIPT::_GET_ENTITY_FIXTURE_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "1417ac690: robbery item lookup (site, kind, index, entity) then 1417ac6d0 writes position/rotation/int to out+8 (same writer as C4D7); scripts loop index < 6A1E count and test DOES_OBJECT_OF_TYPE_EXIST_AT_COORDS(out.f_8, .., out.f_20)"
}
```
