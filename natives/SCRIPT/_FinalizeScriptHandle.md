---
ns: SCRIPT
aliases: ["_FINALISE_CARRIED_ENTITY"]
confidence: rage.tools estimate low
---
## _FINALIZE_SCRIPT_HANDLE

```c
// 0xD718021CFCC036E7
void _FINALIZE_SCRIPT_HANDLE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445D690",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_FINALIZE_SCRIPT_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: the handler takes the script lock and does nothing with its one argument; shared.cs calls it with a positive id during a cleanup; name from order only"
}
```
