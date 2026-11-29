---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ACTION_ENABLED

```c
// 0xD68498E65D4DEE16
void _SET_WANTED_ACTION_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91810",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ACTION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: 145eff090 stores global byte 0x146c6994c, read only by 143922f00 (ANDed with !1421b9b70()); shared clears it once; subsystem not shown; placed by order only"
}
```
