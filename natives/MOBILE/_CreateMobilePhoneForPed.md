---
ns: MOBILE
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_MOBILE_PHONE_FOR_PED

```c
// 0x2EFDEBB5CEDC5AA1
void _CREATE_MOBILE_PHONE_FOR_PED(Entity p0, BOOL p1, int p2, float p3, BOOL p4, Any p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x04C12940",
 "calls": 279,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(ped, unused, state, float, bool, model, bool): 144c22140 -> 144c221a0 gets the ped's phone component (thunk 145245a70), sets the model and the state via 141c97ae0; new: shipped _DESTROY_MOBILE_PHONE_FOR_PED (90BB) calls the same 141c97ae0(component, -1) on the same component, so they are a create/destroy pair, with shipped _GET_MOBILE_PHONE_STATE_FOR_PED reading it; GTA V MOBILE has CREATE_MOBILE"
}
```
