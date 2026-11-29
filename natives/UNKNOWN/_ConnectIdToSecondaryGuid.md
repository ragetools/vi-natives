---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CONNECT_ID_TO_SECONDARY_GUID

```c
// 0x62DA3479F92C2A34
void _CONNECT_ID_TO_SECONDARY_GUID(int p0, int p1, int p2, int p3, int p4);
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
 "rva": "0x04A7FFA0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CONNECT_ID_TO_SECONDARY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id, 4 ints): like 0x161F, called with the four ints of a 16-byte value and again with zeros to reset; 144ab9f10; last before CONTROL_LANDING_GEAR"
}
```
