---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_RELEASE_GROUP

```c
// 0xC18C8131B14C7EA1
void _TAG_RELEASE_GROUP(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468220",
 "calls": 113,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_145a1ae10 -> FUN_141ccb7f0(mgr, group, set): FUN_142a1cc10 finds the group list and calls FUN_142a03930 (the core of 0x4709248C3D8E6098) on each member name; sorts before TAG_RELEASE because _ < end"
}
```
