---
ns: OBJECT
aliases: ["_SET_OBJECT_INTERACTION_PRESET", "_SET_OBJECT_FLAGS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_OBJECT_FLAGS_WITH_EXPIRY

```c
// 0x010C80883550D433
void _SET_OBJECT_FLAGS_WITH_EXPIRY(Object p0, int flags);
```

## Parameters
* **p0**:
* **flags**:

## Research
```json
{
 "rva": "0x04C171F0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Object extension slot 6: +0x18 = flags byte<<32 | (game time + duration), duration from flags&7 (1..4 = 5s/30s/60s/120s, else 0). Scripts pass 0, 24, 40 (low bits 0, so no expiry) on robbery/deal props. | adjudicated (A)"
}
```
