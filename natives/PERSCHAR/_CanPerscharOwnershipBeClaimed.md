---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _CAN_PERSCHAR_OWNERSHIP_BE_CLAIMED

```c
// 0xCFA7227120B4BF6D
BOOL _CAN_PERSCHAR_OWNERSHIP_BE_CLAIMED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7490",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(perschar, priority byte) -> bool: FUN_142145d90 -> FUN_141310390 (owning script thread +0x348 and its priority FUN_141310420): true when no script owns it or the given priority is below the owner's; priorities 8/11/12/15; vocabulary of _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP; _CAN_PED_SEE_TARGET_ENTITY < CAN_PERSCHAR"
}
```
