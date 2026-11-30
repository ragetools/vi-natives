---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ACTIVITY_CALLBACK

```c
// 0x266536A8D986F4B2
void _SET_ACTIVITY_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8DC60",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_ACTIVITY_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "(System.Delegate or 0) marks the script-heap object and passes it to 145b675c0 which stores it; gamemodes registers this.func_... and later clears it with 0"
}
```
