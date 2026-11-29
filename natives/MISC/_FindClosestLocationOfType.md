---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FIND_CLOSEST_LOCATION_OF_TYPE

```c
// 0x19AE747E17A5C889
int _FIND_CLOSEST_LOCATION_OF_TYPE(Vector3 p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD06F0",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(coords, radius, type hash) -> location id: thunk straight to FUN_142f6a2b0, the distance search over location table DAT_149e25070; calls like (vec, 20.0, 0xE347EC05); last of the trio so the plain name sorts after its suffixed siblings; LOCATION is the table's working noun"
}
```
