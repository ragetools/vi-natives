---
ns: MISC
confidence: rage.tools estimate low
---
## _REQUEST_ENVIRONMENT_PRESET

```c
// 0x5F1FCCF0AE7A57DB
BOOL _REQUEST_ENVIRONMENT_PRESET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F440",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_REQUEST_ENVIRONMENT_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "inserts the hash for the current script thread into the map of singleton 0x14856e340 (SET_SNOW subsystem); scripts call it during setup beside TEXT_BLOCK_REQUEST; 0x3CFD releases and 0x53E6 tests the same hash"
}
```
