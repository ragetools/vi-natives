---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SETUP_INTERACTION_PARAMETERS

```c
// 0xF48DDC9DEA4ABEAA
void _SETUP_INTERACTION_PARAMETERS(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045090B0",
 "calls": 51,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SETUP_INTERACTION_PARAMETERS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450f860: gets the class 0xD5CBB7E8 object, copies a 3-cell struct (float f_0 = 2.0/8.0, int, string at +0x10 copied into an owned string) into +0x200..+0x228. Scripts call it after _REQUEST_INTERACTION_PRIORITY on the same interaction id."
}
```
