---
ns: SCRIPT
aliases: ["_0xB233F62AD14982A9"]
confidence: rage.tools exe-ghidra-official
---
## BG_START_CONTEXT_HASH

```c
// 0xB233F62AD14982A9
void BG_START_CONTEXT_HASH(Hash contextHash);
```

## Parameters
* **contextHash**:

## Research
```json
{
 "rva": "0x04BF25D0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Adds the hash to the BG manager's context hash set (max 25, grows/rehashes) unless present; twin of BG_END_CONTEXT_HASH"
}
```
