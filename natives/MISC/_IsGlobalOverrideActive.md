---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_GLOBAL_OVERRIDE_ACTIVE

```c
// 0x81BF65AC657CD72E
BOOL _IS_GLOBAL_OVERRIDE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x044698A0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_GLOBAL_OVERRIDE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0/1; returns DAT_14ab56f20 != 0 (written by 145885500, 14275ff10/ff60, 145ebac70); gamemodes checks it after 0x7BAA80094083D246(1, 0x23CFA1D9); nothing names the flag; sorts HAS_SCRIPT_WITH_NAME_HASH_LOADED < x < IS_IPL_ACTIVE_HASH"
}
```
