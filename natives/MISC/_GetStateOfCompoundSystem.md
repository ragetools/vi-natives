---
ns: MISC
aliases: ["_GET_STATE_OF_ALL_TERRITORIES"]
confidence: rage.tools estimate low
---
## _GET_STATE_OF_COMPOUND_SYSTEM

```c
// 0x8F3A432BAA08CFCE
int _GET_STATE_OF_COMPOUND_SYSTEM(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C700",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_STATE_OF_COMPOUND_SYSTEM",
 "estimate_confidence": "low",
 "estimate_evidence": "(&struct) -> 145efbcf0 copies 24 bytes (3 cells) from DAT_147bd1bb0 inside the compound table block; always returns 1. Scripts call it beside _IS_STATE_FLAG_OF_COMPOUND_SET and F775, then pass field f_10 to a compound helper."
}
```
