---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYER_GET_ITEM_INFO

```c
// 0x5A61BC091BDB0458
void _PLAYER_GET_ITEM_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8EA20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_PLAYER_GET_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &out): 141bca530 runs lookup mode 3 (141bca570) and copies 24 bytes out; nothing else ties it to a subsystem"
}
```
