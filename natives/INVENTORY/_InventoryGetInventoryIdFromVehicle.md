---
ns: INVENTORY
confidence: rage.tools exe-behaviour
---
## _INVENTORY_GET_INVENTORY_ID_FROM_VEHICLE

```c
// 0xE4281958371DFEEC
int _INVENTORY_GET_INVENTORY_ID_FROM_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A330",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: vehicle resolver 140d35050 -> ECS +0x9c -> component 1416a4650, +0x10 object vfunc +8 = inventory id, -1 otherwise; exact vehicle twin of _INVENTORY_GET_INVENTORY_ID_FROM_PED (0x3e8a2d0, the handler just before: 14526e340 -> 1450ab0d0 -> vfunc +8)"
}
```
