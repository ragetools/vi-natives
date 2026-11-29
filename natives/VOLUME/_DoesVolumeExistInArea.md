---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _DOES_VOLUME_EXIST_IN_AREA

```c
// 0xE9287C410F231E23
BOOL _DOES_VOLUME_EXIST_IN_AREA(Vector3 p0, float p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A81130",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(coords, float radius, int[] types) -> bool: 141a20ea0 builds the volume query (radius at +0x10, up to 5 type hashes copied by 141a20f20) and runs 141a20fa0(DAT_14a4bbff8) over the volume grid; scripts pass radius 10 and 5 with types {0x4C35C77A}; X_SUFFIX sorts before DOES_VOLUME_EXIST and after _DOES_VEHICLE_MODEL_HAVE_ANY_TAG"
}
```
