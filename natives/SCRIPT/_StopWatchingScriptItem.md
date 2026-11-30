---
ns: SCRIPT
aliases: ["SET_THREAD_PARAM"]
confidence: rage.tools exe-ghidra-medium
---
## _STOP_WATCHING_SCRIPT_ITEM

```c
// 0x36A8BA7B778D681D
void _STOP_WATCHING_SCRIPT_ITEM(int type, int key);
```

## Parameters
* **type**:
* **key**:

## Research
```json
{
 "rva": "0x029CC620",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "removes key (same mapping as 0xC148) from current thread list +0x4b8[type] by swap-with-last; shared.cs calls it when the last listener for a key is removed",
 "estimate": "SCRIPT::SET_THREAD_PARAM",
 "estimate_confidence": "low"
}
```
