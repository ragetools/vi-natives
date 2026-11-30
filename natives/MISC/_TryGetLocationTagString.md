---
ns: MISC
aliases: ["TUNABLE_TRY_GET_FLOAT"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_TAG_STRING

```c
// 0xA04DB08D465E063D
BOOL _TRY_GET_LOCATION_TAG_STRING(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04509EF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_TAG_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dcb0: second store lookup by id returns a pointer; copies an 8-byte value (pointer-sized, likely a string) into *out; Method_7 of the same typed-value wrapper class as 0x6AB1."
}
```
