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
 "estimate_evidence": "confidence:low: (enum 0..4) -> float from table 0x1463409e0 {3,1,3,3,3}, else -1 (142c19580); criminalfail multiplies 874F(0) by 2.2; bracket GET_DAY_OF_MONTH_FROM_SECONDS..GET_DIFFERENCE_BETWEEN_TIMES"
}
```
