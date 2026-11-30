---
ns: SCRIPT
aliases: ["SET_THREAD_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _START_WATCHING_SCRIPT_ITEM

```c
// 0xC148E39994ED217E
void _START_WATCHING_SCRIPT_ITEM(int type, int key);
```

## Parameters
* **type**:
* **key**:

## Research
```json
{
 "rva": "0x029CC5D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "appends key (type 0 hashes mapped to index via table 0x146307790) to current thread list +0x4b8[type] if absent, growing it; shared.cs calls it when the first listener for a key is added",
 "estimate": "SCRIPT::SET_THREAD_FLAG",
 "estimate_confidence": "low"
}
```
