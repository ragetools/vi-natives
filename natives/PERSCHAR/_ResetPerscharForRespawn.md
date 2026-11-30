---
ns: PERSCHAR
aliases: ["_RESET_PERSCHAR_FOR_HASH"]
confidence: rage.tools estimate low
---
## _RESET_PERSCHAR_FOR_RESPAWN

```c
// 0x0AAD7B58C8BA092A
void _RESET_PERSCHAR_FOR_RESPAWN(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5280",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_RESET_PERSCHAR_FOR_RESPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "(perschar key) -> 141110f60: if spawned (145168730) resets the instance (142857bc0), else resets the table record +0x158 (zeroes +0x18); scripts call it right after _RESET_PERSCHAR_SCHEDULE with the same value"
}
```
