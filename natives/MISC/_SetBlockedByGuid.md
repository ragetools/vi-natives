---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_BLOCKED_BY_GUID

```c
// 0xC5C952003FAF24C7
void _SET_BLOCKED_BY_GUID(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E5C0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_BLOCKED_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "(2-cell guid, bool): hashes the guid (SetRain-shared key fn), if content map 14a922c08 holds it, 1 inserts the key into set 14a922ce8, 0 removes it; gamemodes calls 1 in one task method and 0 in its counterpart."
}
```
