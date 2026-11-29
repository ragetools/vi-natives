---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_COORDS

```c
// 0xB1C514F4193141C0
BOOL _TRY_GET_POI_COORDS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92B40",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_GET_POI_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &vector) -> bool: 142b14cf0 looks the id up in the manager DAT_1498f80b8 and writes a 16-byte vector; scripts copy x/y/z into their own struct"
}
```
