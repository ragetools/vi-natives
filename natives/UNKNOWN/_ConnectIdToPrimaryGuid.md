---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CONNECT_ID_TO_PRIMARY_GUID

```c
// 0x161F03958F48C2E0
void _CONNECT_ID_TO_PRIMARY_GUID(int p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04A7FF40",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CONNECT_ID_TO_PRIMARY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id, 4 ints): gamemodes passes an id and a 16-byte value split into four ints; 144aba910 (not decompiled); same shape as 0x62DA; ordered between 0x18F2 and 0x62DA"
}
```
