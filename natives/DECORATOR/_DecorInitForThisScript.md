---
ns: DECORATOR
confidence: rage.tools exe-ghidra-consensus-3
---
## _DECOR_INIT_FOR_THIS_SCRIPT

```c
// 0x59921BFD86FE1993
void _DECOR_INIT_FOR_THIS_SCRIPT();
```

## Research
```json
{
 "rva": "0x03CDA550",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "0x1457681b0 creates singleton 0x1492e0478 on first use and registers callbacks for the current thread's type registry (thread +0x270); one call at the start of a gamemodes function; window DECOR_GET_INT..DECOR_IS_REGISTERED_AS_TYPE | third blind reading agrees: _DECOR_INIT_FOR_SCRIPT"
}
```
