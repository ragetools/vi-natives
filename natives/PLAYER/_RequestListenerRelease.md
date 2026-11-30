---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REQUEST_LISTENER_RELEASE

```c
// 0x43DE909335093488
void _REQUEST_LISTENER_RELEASE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04505910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_LISTENER_RELEASE",
 "estimate_confidence": "low",
 "estimate_evidence": "(id): FUN_140e067e0 finds the id in table 0x147bc4e38 (stride 0x18) and decrements its count +8 (a refcount release); one call in shared cleanup followed by a 0x9552 still-referenced check"
}
```
