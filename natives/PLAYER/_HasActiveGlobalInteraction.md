---
ns: PLAYER
aliases: ["_HAS_ACTIVE_PATH_LINK"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_ACTIVE_GLOBAL_INTERACTION

```c
// 0xF1249BCCAA424A1E
BOOL _HAS_ACTIVE_GLOBAL_INTERACTION();
```

## Return value

## Research
```json
{
 "rva": "0x04502620",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Returns whether a global index is not -1; the one caller returns false early if a required-flag bit is set and this is false. | third blind reading agrees: _HAS_ACTIVE_INTERACTION"
}
```
