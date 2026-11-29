---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPT_GLOBAL_FLAG

```c
// 0xB4856771BA4C94BC
void _SET_SCRIPT_GLOBAL_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91170",
 "calls": 67,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_GLOBAL_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index, bool) -> 144aa0390 sets/clears bit index of the global bitset DAT_14a922eb0, copied into a per-frame condition context by 140410080 (the same module reads the cooldown map 14a922ed0 and the per-script map 14a922d08); indices 3, 10, 13, 16, 29, 31 from story scripts"
}
```
