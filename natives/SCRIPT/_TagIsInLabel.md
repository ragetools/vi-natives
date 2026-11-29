---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_IS_IN_LABEL

```c
// 0xF0F51573FDBB2B13
BOOL _TAG_IS_IN_LABEL(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467E00",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag, label) -> bool: 1444717b0 -> 142a1d660(mgr, tag, 0, label), the core of 0xE5E8 (tag, scope, hash) with no scope; scripts test labels such as 0x768ACB52 before FREEZE_ENTITY_POSITION and 0x1908BAF6 before _SET_ENTITY_LIGHTS_ENABLED; word forced between 0xE5E8 _TAG_IS_IN_GROUP and 0x2628 _TAG_IS_IN_LIST"
}
```
