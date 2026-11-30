---
ns: PHYSICS
aliases: ["TASK_ADJUST_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ROPE_RELEASE_ATTACHMENT_BY_KEY

```c
// 0xDC34AEAED0861330
void _ROPE_RELEASE_ATTACHMENT_BY_KEY(Entity rope, Any* key);
```

## Parameters
* **rope**:
* **key**:

## Research
```json
{
 "rva": "0x044619D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Rope resolver; builds a key from the variant ref (type 1, sub-type 1 or 2) and removes every attachment (0x120-byte entries at +0x48) whose id at +0xf0 equals it via 145978110, the release routine of _ROPE_RELEASE_ENTITY/_FROM_END. | adjudicated (B)"
}
```
