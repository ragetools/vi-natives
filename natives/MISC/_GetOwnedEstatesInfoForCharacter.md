---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_OWNED_ESTATES_INFO_FOR_CHARACTER

```c
// 0x8CAFBB99DFF17B5F
Any _GET_OWNED_ESTATES_INFO_FOR_CHARACTER(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0445E5D0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_OWNED_ESTATES_INFO_FOR_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "same arguments and filler 1415b2b10 as AEC2 but builds an array of 8-cell records type 0x444C64693E7DF60F; gamemodes iterates it, skipping flag 2 at +0x2C and 'valet_parking'; nouns guessed"
}
```
