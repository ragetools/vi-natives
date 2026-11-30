---
ns: MISC
aliases: ["COMPANION_RESET"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CONTEXT_CLEAR_ALL

```c
// 0xD5FD94BF940D8933
void _CONTEXT_CLEAR_ALL();
```

## Research
```json
{
 "rva": "0x03CCF600",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Walks and clears the same hash-keyed registry tables used by the neighbours (all entries freed, counters zeroed). Called from a virtual Method_4 once. | third blind reading agrees: _CONTEXT_CLEAR_ALL"
}
```
