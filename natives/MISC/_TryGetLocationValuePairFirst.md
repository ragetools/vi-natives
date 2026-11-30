---
ns: MISC
aliases: ["TUNABLE_TRY_GET_STRING_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE_PAIR_FIRST

```c
// 0x67EA04702D722FD5
BOOL _TRY_GET_LOCATION_VALUE_PAIR_FIRST(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A0D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_VALUE_PAIR_FIRST",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450db50: second store lookup (id,key) returns a record; out = its first int; Method_13 of the typed-value wrapper, sibling of 0x0872 (second int)."
}
```
