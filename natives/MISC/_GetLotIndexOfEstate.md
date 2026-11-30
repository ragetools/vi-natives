---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LOT_INDEX_OF_ESTATE

```c
// 0x89DBDF4C7826D5EE
Any _GET_LOT_INDEX_OF_ESTATE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445E2F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_LOT_INDEX_OF_ESTATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash or 0, bool)->u16, 0xff if none: looks the hash up in the estate definition table (1414d9d20) and walks its 0x40-stride records (+0x50, flags bit0/bit1) via 142b21da0; story script tests the low byte > 0; noun guessed"
}
```
