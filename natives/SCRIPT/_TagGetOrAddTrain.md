---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_OR_ADD_TRAIN

```c
// 0x1970F7D08DCC69EC
BOOL _TAG_GET_OR_ADD_TRAIN(unsigned int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467160",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope) -> bool: 1444740f0 -> 142a06080: MOV [RSP+0x20],0x3C8E7B9D (joaat \"train\") then 1429fa0f0; between SCENARIO_POINT and shipped _TAG_GET_OR_ADD_VEHICLE; used by the escort mission"
}
```
