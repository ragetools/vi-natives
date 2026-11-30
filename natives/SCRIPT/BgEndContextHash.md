---
ns: SCRIPT
aliases: ["_0xBE7D321792EBCE8B"]
confidence: rage.tools exe-ghidra-official
---
## BG_END_CONTEXT_HASH

```c
// 0xBE7D321792EBCE8B
void BG_END_CONTEXT_HASH(Hash contextHash);
```

## Parameters
* **contextHash**:

## Research
```json
{
 "rva": "0x04BF23F0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Removes the hash from the BG manager's context hash set (+0x160 buckets, +0x170 count, freelist +0x178); twin of BG_START_CONTEXT_HASH 0xB233F62AD14982A9"
}
```
