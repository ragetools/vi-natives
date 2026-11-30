---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_SCRIPT_AREA_INSTANCES

```c
// 0x677D547AB69E8E97
Any _GET_ALL_SCRIPT_AREA_INSTANCES();
```

## Return value

## Research
```json
{
 "rva": "0x03E84A40",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_SCRIPT_AREA_INSTANCES",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; walks the pool at 1498f81f0 (0x50-byte entries), filters each with a predicate and returns a new script array of type 0x269040BC. shared.cs scans the array to match a record near D502 (script area) users."
}
```
