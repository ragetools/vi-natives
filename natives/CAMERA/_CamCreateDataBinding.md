---
ns: CAMERA
confidence: rage.tools estimate low
---
## _CAM_CREATE_DATA_BINDING

```c
// 0xE217F6D11336F48E
Any _CAM_CREATE_DATA_BINDING(Any* p0, Any p1, Entity p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CCDAA0",
 "calls": 12,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "CAMERA::_CAM_CREATE_DATA_BINDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143ceac10/143ceac90(scriptObj, id, 2 cells): 1444b56d0(id) count, 143cdba00 lookup, 140aeb590 creates an object filled by 140e5eee0 per element, returns its handle (145171ec0); first two cells are a script heap object; the bracket forces the CAM_ prefix; operation not settled"
}
```
