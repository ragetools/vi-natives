---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_GUID_OBJECT_TARGET

```c
// 0x07D64BA4BED55C55
void _CLEAR_GUID_OBJECT_TARGET(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7FA20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLEAR_GUID_OBJECT_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (16-byte id): 144a98810 resolves the id to an object, 1456cebf0 zeroes its +0x550 and, under conditions on +0x478/+0x49b, calls 14064d4c0 with 0.0; between 0xBF4D and CLEAR_LAST_DRIVEN_VEHICLE"
}
```
