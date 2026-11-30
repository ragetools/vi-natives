---
ns: SCRIPT
aliases: ["_0x10793BF8FF8B4B75"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _UNREGISTER_CALLBACK_FOR_THIS_SCRIPT

```c
// 0x10793BF8FF8B4B75
void _UNREGISTER_CALLBACK_FOR_THIS_SCRIPT(Any callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x03CD9BE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "0x143cdb670 looks up the calling thread (+0x348) in map 0x1492e0450, swap-removes the entry whose delegate handle equals the argument and drops the thread's entry when empty; the one site passes this.func_11AB39 on dispose. | adjudicated (A)"
}
```
