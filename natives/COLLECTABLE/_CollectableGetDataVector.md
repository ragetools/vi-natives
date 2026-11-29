---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_VECTOR

```c
// 0x34C0078901D1C621
BOOL _COLLECTABLE_GET_DATA_VECTOR(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF160",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(collectable, key, &out): data value vfunc +0x38 writes 16 bytes; the wrapper compares the result with bytes_equal_12 against the zero vector Global_E0 and returns it as a packed Vector3; last typed getter before _COLLECTABLE_GET_NUM_FOUND"
}
```
