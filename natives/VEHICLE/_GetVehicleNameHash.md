---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_VEHICLE_NAME_HASH

```c
// 0x987CB4E695EEC1BF
unsigned int _GET_VEHICLE_NAME_HASH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86E10",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle: component 0x1E +0x2e0 item key in DAT_14a922f20 -> record+0x10 -> +0xc, else archetype+0x60 model in DAT_14a922f30 -> +0xb0; result boxed as HashString in UI text; sorts after GET_VEHICLE_MODEL_VALUE"
}
```
