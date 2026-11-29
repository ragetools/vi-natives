---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_MAPPED_GUID

```c
// 0x1709ABE3666B28F6
BOOL _TRY_GET_MAPPED_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD9810",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_MAPPED_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &Guid) -> bool: 0x142f74a70 binary-searches the 20-byte entries of table [0x1492dfb80]+0xc0 (count +0xc8) by hash and copies the 16 bytes after the key; scripts pass Guid.Empty and use the Guid when true; TRY_GET between TRY_GET_LOCATION_STATE and TRY_REGISTER_ (both estimates)"
}
```
