---
ns: OBJECT
confidence: rage.tools exe-behaviour+list-signature-differs
---
## CREATE_OBJECT

```c
// 0x62D7F2A8EC299D67
Any CREATE_OBJECT(Any p0, Vector3 p1, BOOL p2, BOOL p3, BOOL p4, BOOL p5, int p6, Any p7, int p8);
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
* **p8**:

## Return value

## Research
```json
{
 "rva": "0x04C12A70",
 "calls": 5,
 "arg_cells": 10,
 "return_cells": 1,
 "evidence": "(64-bit model, Vector3, isNetwork, scriptHost, unused cell, dynamic, int, cell, call-site id) -> 144c21710 -> 144c217d0(model, pos, 0, ...), the creator 0xB5D9 uses with the offset flag 0 and one bool fewer (GTA V CREATE_OBJECT vs CREATE_OBJECT_NO_OFFSET); returns a Task (callers test System.Threading.Tasks.Task.get_IsCompleted); sorts right after CREATE_OBJECT_NO_OFFSET; wave-3 0x5E25 _CREATE_OBJ"
}
```
