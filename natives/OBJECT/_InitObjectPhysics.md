---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _INIT_OBJECT_PHYSICS

```c
// 0x47A38E27535068A9
BOOL _INIT_OBJECT_PHYSICS(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C140D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Object -> 145e907e0: checks component 1450449c0 flags, activates a physics instance (1454355a0), creates missing components (140ae0b10/140e13ed0) and returns whether it is ready; callers test it before positioning. | third blind reading agrees: _INIT_OBJECT_PHYSICS"
}
```
