---
ns: SCRIPT
aliases: ["_0xF25ED533A8CC8962"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNREGISTER_CALLBACK_HANDLER

```c
// 0xF25ED533A8CC8962
void _UNREGISTER_CALLBACK_HANDLER(Any callback);
```

## Parameters
* **callback**:

## Research
```json
{
 "rva": "0x03CD9C30",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Takes one cell, no script call sites; shape only. | third blind reading agrees: _UNREGISTER_CALLBACK"
}
```
