---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_IS_REGISTERED

```c
// 0xED2B2554E328B4B2
BOOL _TAG_IS_REGISTERED(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467F20",
 "calls": 186,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1444713d0 -> FUN_142a193d0: current context FUN_1417f8520, then FUN_1429eebb0(ctx, nameHash) -> bool; scripts test it before using a named entity"
}
```
