---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SHATTER_OBJECT

```c
// 0x77C9FD563BA89632
void _SHATTER_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95560",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SHATTER_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> 144a9aea0: component 14523f870 record, 14120dcf0 check, then 142523f50(..., 1.0, ...) with record fields +0x18/+0x1c, and 1401de7d0 unless 14501d380; one call right after ATTACH_ENTITY_TO_ENTITY; name from the earlier estimate, not confirmed"
}
```
