---
ns: MISC
aliases: ["TUNABLE_TRY_GET_TEXT_LABEL_HASH"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_VALUE_PAIR_SECOND

```c
// 0x0872A3BC859C70FC
BOOL _TRY_GET_LOCATION_VALUE_PAIR_SECOND(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0450A130",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_VALUE_PAIR_SECOND",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450db10: same (id,key) lookup in the second store as 0x67EA, out = int at record+4; Method_14 of the typed-value wrapper."
}
```
