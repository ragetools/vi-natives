---
ns: VEHICLE
confidence: rage.tools exe-behaviour
---
## _GET_ALL_VEHICLE_MODEL_TAGS

```c
// 0x9069370E191C5863
void _GET_ALL_VEHICLE_MODEL_TAGS(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81B90",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(model, &int[] out) void: finds the model in the vehicle item table DAT_14a922f30 (as 0x59FF), takes its tag list (1401ec9a0 of +0x10) and copies it into the script array; native.cs wraps it beside _DOES_VEHICLE_MODEL_HAVE_ANY_TAG and loops the hashes; sorts right before _GET_ALL_VEHICLE_TAGS, the per-vehicle version"
}
```
