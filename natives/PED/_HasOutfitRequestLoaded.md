---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_OUTFIT_REQUEST_LOADED

```c
// 0xFCB8DFE9665755DB
BOOL _HAS_OUTFIT_REQUEST_LOADED(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89020",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_OUTFIT_REQUEST_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "Normalises a 12-byte typed reference (type nibble 0..4) and looks the (dword,dword) pair up in a hashed map under lock 0x147895a98, next to the outfit collection lock; scripts gate on it for two stored requests before continuing."
}
```
