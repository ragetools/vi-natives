---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_VEHICLE_ASYNC

```c
// 0xD726B338CE1546BF
Any _CREATE_VEHICLE_ASYNC(Any p0, Any p1, Any p2, Any p3, Any p4, BOOL p5, Any p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Return value

## Research
```json
{
 "rva": "0x04A801F0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "144ab94c0 builds a creation request from a 6-cell setup struct, registers it in DAT_14a922f10 (beside the vehicle item table) and returns an async task; shared.cs awaits it and checks DOES_ENTITY_EXIST on the result. | third blind reading agrees: _CREATE_VEHICLE_FROM_SPAWN_DATA_ASYNC"
}
```
