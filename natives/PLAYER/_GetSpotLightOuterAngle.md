---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPOT_LIGHT_OUTER_ANGLE

```c
// 0xFCF65A8A1F781AF0
float _GET_SPOT_LIGHT_OUTER_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501DB0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(light) -> float radians: FUN_1445165e0 = light record +0x64 * 0.0174533; read with 0x31E7 for light type 1, the value the clamped setter 0x7F91 writes"
}
```
