---
ns: MISC
aliases: ["_CLEAR_LOCATION_FLAG"]
confidence: rage.tools estimate low
---
## _CLEAR_SCRIPT_CONTENT_STATE

```c
// 0xC663AE0D5D968A80
void _CLEAR_SCRIPT_CONTENT_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCE580",
 "calls": 394,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_SCRIPT_CONTENT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea6e0 switches on the type: 0 disables a content location (shared with 0x4800 enable path), 2 removes the running thread's claim on the location manager entry, and so on. Scripts pass (hash, 10) once when an active flag is set, then clear the flag."
}
```
