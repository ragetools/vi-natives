---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ESTATE_OWNER_CHARACTERS

```c
// 0x53C4A60D683DA651
Any _GET_ESTATE_OWNER_CHARACTERS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445DF70",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_ESTATE_OWNER_CHARACTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> script u32 array from the 147bd5a40 record via thread service 0xfb9ed3d410edb0d9; 22 call sites iterate it and compare elements with the player's character hash"
}
```
