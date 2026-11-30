---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_SPAWN_POSITIONS_OF_COMPOUND

```c
// 0x107BB423DDF436EA
void _CLEAR_SPAWN_POSITIONS_OF_COMPOUND(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06650",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_SPAWN_POSITIONS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "compound record by hash (142ace480, map 147bd1c80): zeroes +0x68/+0x6c and frees the position list +0x70; called in compound cleanup right after REMOVE_IPL_HASH"
}
```
