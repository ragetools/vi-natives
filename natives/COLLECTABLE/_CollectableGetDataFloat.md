---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_FLOAT

```c
// 0x9E7143820E68C2C3
BOOL _COLLECTABLE_GET_DATA_FLOAT(int p0, int p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCEF20",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(item hash, attribute hash, &float) -> found: FUN_143ce9ec0, vfunc +0x30 stored with VMOVSS; shared.cs func_1A8F49 tries this before category getter 0xE058; follows the bool getter 0xD166 in handler order"
}
```
