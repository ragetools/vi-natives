---
ns: OBJECT
confidence: rage.tools exe-behaviour+list-signature-differs
---
## CREATE_PICKUP_ROTATE

```c
// 0x81F5674876E7FB8D
Entity CREATE_PICKUP_ROTATE(unsigned int p0, Vector3 p1, Vector3 p2, unsigned int p3, int p4, int p5, BOOL p6, Any p7, int p8, float p9, Entity p10, int p11);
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
* **p9**:
* **p10**:
* **p11**:

## Return value

## Research
```json
{
 "rva": "0x04C12BA0",
 "calls": 12,
 "arg_cells": 15,
 "return_cells": 2,
 "evidence": "15 cells: pickup hash, vec3 position, vec3 rotation, three ints, bool, flags (0x881000), ints, model; returns a 2-cell pickup; sits immediately before CREATE_PICKUP, where CREATE_PICKUP_ROTATE sorts (underscore below end of name); callers follow with GET_PICKUP_OBJECT / DOES_PICKUP_EXIST; literal pickup_generic"
}
```
