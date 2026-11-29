---
ns: PLAYER
confidence: rage.tools estimate low
---
## _INHIBIT_INTERACTION

```c
// 0x5960D85E51D7D4E1
void _INHIBIT_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045029D0",
 "calls": 363,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_INHIBIT_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle): sets bit 5 of +0x8C (FUN_1420f4aa0) right after an interaction is configured, cleared later by 0x9D69; verb invented"
}
```
