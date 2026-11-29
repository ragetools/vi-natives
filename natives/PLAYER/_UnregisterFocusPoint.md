---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_FOCUS_POINT

```c
// 0xD5763288B2950DA6
void _UNREGISTER_FOCUS_POINT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A370",
 "calls": 39,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_FOCUS_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> FUN_145e539a0 -> FUN_140ae5d10(&id): finds the id in the sorted 0x1c-byte registry DAT_1478b1a68 (lock 0x1478b1a40) and removes it; ids come from 0x11FC6C41BCF22916 (struct with entity or coords, rva 0x4504990, just before _REGISTER_GENERIC_INTERACTIVE_FOCUS) and are released right after _UNREGISTER_INTERACTIVE_FOCUS of the paired 0x2C9D id; mirror position of 0x11FC in the"
}
```
