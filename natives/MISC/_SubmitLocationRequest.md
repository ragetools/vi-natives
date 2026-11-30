---
ns: MISC
confidence: rage.tools estimate low
---
## _SUBMIT_LOCATION_REQUEST

```c
// 0xC3485200EFB3AAFE
BOOL _SUBMIT_LOCATION_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD9540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_SUBMIT_LOCATION_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> bool: 0x143cdbe70 records (calling thread +0x348, hash) in list 0x1492dfb20 unless already present, then inserts the hash into set 0x149e25470 of the location module; shared.cs calls it once with 0x04229453."
}
```
