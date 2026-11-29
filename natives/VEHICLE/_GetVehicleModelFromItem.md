---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_MODEL_FROM_ITEM

```c
// 0x745232A5EAF4CDBF
Any _GET_VEHICLE_MODEL_FROM_ITEM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86CA0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "item key -> vehicle item table DAT_14a922f20, returns record+0x10 -> +0x18; native.func_00114A classifies the result with IS_THIS_MODEL_A_* and 0xC25D maps it to a blip, so it is a model hash; FROM < NUMBER_OF_SEATS"
}
```
