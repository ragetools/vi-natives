---
ns: TASK
confidence: rage.tools estimate low
---
## _IS_ANIM_ITEM_DEBUG_ENABLED

```c
// 0x883D8E165F579543
int _IS_ANIM_ITEM_DEBUG_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x049531E0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "TASK::_IS_ANIM_ITEM_DEBUG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 0: constant-0 stub (no Ghidra function; bytes MOV qword [ret],0; RET); B407AF85 branches on == 0; siblings 0x883D8E17 (0) and 0x883D8E18 (1)"
}
```
