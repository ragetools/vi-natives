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
 "estimate_evidence": "confidence:low: (compound hash) -> thunk 142afb3b0: frees and zeroes the position list +0x68/+0x6c/+0x70 of the compound record that 9F0D appends to; called in compound cleanup beside REMOVE_IPL_HASH; noun follows 9F0D"
}
```
