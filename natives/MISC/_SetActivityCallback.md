---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ACTIVITY_CALLBACK

```c
// 0x266536A8D986F4B2
void _SET_ACTIVITY_CALLBACK(Any* p0);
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
 "estimate_evidence": "confidence:low: (System.Delegate or 0) -> marks the script-heap object and passes it to 145b675c0 (141d82f00 stores it); scripts register new System.Delegate(this, func) and clear it with 0; same handler shape as 0x5860304CCB943C5F; what fires it unknown; between 0x13BA and 0xE92A"
}
```
