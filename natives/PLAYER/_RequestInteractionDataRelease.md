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
 "estimate_evidence": "confidence:low: (u64 key): FUN_141626660 removes the entry keyed by the 64-bit value from the interaction library's hash map +0x7BE0/+0x7BE8 (count +0x7BF0); scripts pass 64-bit literals right after 0x5D7F2C20(delegate), or an entity model hash; what the map holds is unknown"
}
```
