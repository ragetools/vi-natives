---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_JURISDICTION_POINT_COORDS

```c
// 0xFB7FCD582A0EF376
Entity _GET_JURISDICTION_POINT_COORDS(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E86180",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "LAW::_GET_JURISDICTION_POINT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1420a1790(area, type<=2, index) returns Vector3 from entry +0x10 list (stride 0x30) of extension 0x67; script loops index < 0679's count"
}
```
