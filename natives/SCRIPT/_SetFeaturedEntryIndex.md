---
ns: SCRIPT
aliases: ["_0x2C6E0E183E98C78F"]
confidence: rage.tools estimate low
---
## _SET_FEATURED_ENTRY_INDEX

```c
// 0x2C6E0E183E98C78F
void _SET_FEATURED_ENTRY_INDEX(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2FB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_FEATURED_ENTRY_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "Allocates a 0x10-byte message (vtable 146197fb0) holding the int and pushes it on a lock-free queue of a script-side manager; one shared.cs virtual method beside a call estimated as UNLOCK_SET_UNLOCKED; meaning a guess"
}
```
