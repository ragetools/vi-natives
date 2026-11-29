---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CANCEL

```c
// 0x31D7A1B3F5B2A613
void _TAG_CANCEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465D90",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CANCEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag) -> 144479260 -> 1429ee840 resolves (tag, current script) to the record id (+0x13058) and calls 14299ac40(mgr, id, 0): for state 2 cancels the request, for spawned states releases it and deletes per record type (ped 140077970, train 140beb460, pickups 141276960); scripts call it when the tag's entity does not exist, else SET_FLAG + _TAG_DISMISS"
}
```
