---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REQUEST_INTERACTION_DATA_RELEASE

```c
// 0xE41ABC868C0EEA17
void _REQUEST_INTERACTION_DATA_RELEASE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045057D0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_INTERACTION_DATA_RELEASE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141626650 removes the entry keyed by the 64-bit value from the interaction library hash map +0x7be0 (count +0x7bf0); scripts pass 64-bit literals or GET_ENTITY_MODEL results at cleanup."
}
```
