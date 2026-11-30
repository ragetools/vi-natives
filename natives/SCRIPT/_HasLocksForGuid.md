---
ns: SCRIPT
aliases: ["HAS_INTERIOR_LOADED_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _HAS_LOCKS_FOR_GUID

```c
// 0xDE48D6CE4243AB4E
BOOL _HAS_LOCKS_FOR_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A880B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_HAS_LOCKS_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "16-byte GUID -> GUID map DAT_14a922c08 record: true when +0x64 is nonzero or any list entry (+0x74 count, +0x78) has byte +4 set; complement-like of 0x4CA9; noun is a guess"
}
```
