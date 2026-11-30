---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEFAULT_DELAY_FOR_TYPE

```c
// 0x874FA571DF2E3C4B
float _GET_DEFAULT_DELAY_FOR_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1520",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEFAULT_DELAY_FOR_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "143ce2ce0 returns a float from table 0x1463409e0 for type 0..4, else -1.0. criminalfail multiplies X(0) by 2.2 into a global timer; what the table measures is a guess."
}
```
