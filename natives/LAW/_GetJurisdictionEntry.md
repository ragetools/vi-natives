---
ns: LAW
aliases: ["_GET_JURISDICTION_POINT_COORDS"]
confidence: rage.tools estimate low
---
## _GET_JURISDICTION_ENTRY

```c
// 0xFB7FCD582A0EF376
Entity _GET_JURISDICTION_ENTRY(int p0, int p1, int p2);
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
 "estimate": "LAW::_GET_JURISDICTION_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "(area, type<3, index) returns Vector3 at entry list +0x10 + index*0x30 of area extension 0x67; zero when out of range; paired with 0x0679's count in shared.cs."
}
```
