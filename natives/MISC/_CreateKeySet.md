---
ns: MISC
confidence: rage.tools estimate low
---
## _CREATE_KEY_SET

```c
// 0x62B782D3EC007F84
Any _CREATE_KEY_SET(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03ED6F10",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_CREATE_KEY_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "140D6A0D0 allocates a 0x48-byte managed object from pool 0x1498FA550 and copies count 16-byte entries (hash pairs plus a type byte) into it, returning the handle; no order window."
}
```
