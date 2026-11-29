---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _DOES_VEHICLE_MODEL_HAVE_ANY_TAG

```c
// 0xEE98B7EB81B808CC
BOOL _DOES_VEHICLE_MODEL_HAVE_ANY_TAG(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A810D0",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(modelHash, int[] tags) -> bool: 14213d1e0 binary-searches the model table DAT_14a922f30 (+0x20 model) and tests whether any array element is in the definition's tag list (+0x10 -> 1401ec9a0); scripts pass GET_ENTITY_MODEL with tags boat/watercraft/van/ELECTRIC; between DOES_VEHICLE_HAVE_ROOF and DOES_VOLUME_EXIST"
}
```
