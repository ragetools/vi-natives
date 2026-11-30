---
ns: SCRIPT
aliases: ["_0xFBC5DA887D632DD1"]
confidence: rage.tools exe-ghidra-official
---
## BG_GET_SCRIPT_ID_FROM_NAME_HASH

```c
// 0xFBC5DA887D632DD1
int BG_GET_SCRIPT_ID_FROM_NAME_HASH(Hash nameHash);
```

## Parameters
* **nameHash**:

## Return value

## Research
```json
{
 "rva": "0x04BF24A0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Scans BG manager entries for name hash at +0x1c and returns its index, else -1"
}
```
