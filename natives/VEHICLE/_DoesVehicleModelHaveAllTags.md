---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _DOES_VEHICLE_MODEL_HAVE_ALL_TAGS

```c
// 0x59FFCC19B9968A8C
BOOL _DOES_VEHICLE_MODEL_HAVE_ALL_TAGS(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A81070",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(model, int[] tags) -> bool: 14213d330 finds the model in the vehicle item table DAT_14a922f30 (sorted on +0x20, base DAT_14ab83ec0, valid +0x19 == 1), takes its tag list (1401ec9a0 of +0x10) and returns 0 as soon as one script tag is missing; sits right before _DOES_VEHICLE_MODEL_HAVE_ANY_TAG (ALL < ANY); scripts call it on GET_ENTITY_MODEL"
}
```
