---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _IS_SCENARIO_INFO_FLAG_SET

```c
// 0xCAE602E79CABC8C5
BOOL _IS_SCENARIO_INFO_FLAG_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044601D0",
 "calls": 28,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(point, flag index) -> bool: 144482a10 finds the point in 14ab5d000, takes its type index (+0x4c), the type info via 144f1ba00, tests the bit in info+0x28; literals 11, 130, 132; bracket unordered, between scenario listing-guesses"
}
```
