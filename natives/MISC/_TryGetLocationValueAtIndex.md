---
ns: MISC
aliases: ["_TRY_GET_LOCATION_VALUE"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE_AT_INDEX

```c
// 0x48C6960883FA7617
BOOL _TRY_GET_LOCATION_VALUE_AT_INDEX(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A010",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_VALUE_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450dbc0: second store, copies an int array for id into a temporary, out = tmp[index] in range; shared loops i < 0xEA6D(p1) and appends each value (Method_12 of the typed-value wrapper)."
}
```
