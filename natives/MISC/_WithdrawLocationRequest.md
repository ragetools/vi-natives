---
ns: MISC
confidence: rage.tools estimate low
---
## _WITHDRAW_LOCATION_REQUEST

```c
// 0x8EB367D7044B2F79
BOOL _WITHDRAW_LOCATION_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD9EA0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_WITHDRAW_LOCATION_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdb0c0 removes (current thread, hash) from list 0x1492dfb20 and on success erases hash from set 0x149e25470, returning whether it was found; inverse of 0xC348; shared.cs calls it once when its flag f_3C is set"
}
```
