---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_BETWEEN_VECTORS

```c
// 0x53DA6DDBC0DADAA4
Vector3 _QUATERNION_BETWEEN_VECTORS(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D024D0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "1455db3b0: shortest-arc rotation from a (cells0-1) to b (cells2-3): normalize both, d=dot; |d-1|<1e-6 -> identity (0,0,0,1); d near -1 -> axis swapped for a perpendicular unit axis; else normalize(a x b, d+1)"
}
```
