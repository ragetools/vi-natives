---
ns: SCRIPT
aliases: ["_0xAD59FE9380432403"]
confidence: rage.tools estimate low
---
## _REGISTER_GLOBAL_CALLBACK

```c
// 0xAD59FE9380432403
void _REGISTER_GLOBAL_CALLBACK(Any handle);
```

## Parameters
* **handle**:

## Research
```json
{
 "rva": "0x03CD5780",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_GLOBAL_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the 64-bit handle (56-bit compare) in the script resource list at 0x1492df6b8; if absent allocates a slot from the per-thread pool and adds it; the remove twin is 0xF25ED533A8CC8962"
}
```
