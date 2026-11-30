---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SCRIPT_THREAD_PRIORITY

```c
// 0x8CABC09D884F1D98
void _SET_SCRIPT_THREAD_PRIORITY(int threadId, int value);
```

## Parameters
* **threadId**:
* **value**:

## Research
```json
{
 "rva": "0x04BDB690",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_141907520 looks up the script thread by id (FUN_144f61f30), skips state 7 and threads whose vfunc +0x58 is false, and stores the byte at thread+0x3b3. Scripts pass GET_ID_OF_THIS_THREAD() with 0, 1 or 10. | third blind reading agrees: _SET_SCRIPT_THREAD_PRIORITY"
}
```
