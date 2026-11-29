---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_SET_LIST_PED_STATE

```c
// 0x994D249873256FCA
void _TAG_SET_LIST_PED_STATE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468470",
 "calls": 77,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "14446f8b0: finds a list by hash (1417b9080), requires list type ped 0x34D90761, resolves each member name to a ped (142a05390, the core 0x562C7EF61621054C also uses) and calls the DECOR_SET_INT core 143cdae20(ped, 0x4C481189, arg2); 0x4C481189 is the ped state decorator scripts set to 0..6"
}
```
