---
ns: STREAMING
confidence: rage.tools estimate medium
---
## _DEACTIVATE_GAMEMODE_CONTENT

```c
// 0xB0584804833510A0
BOOL _DEACTIVATE_GAMEMODE_CONTENT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1A920",
 "calls": 578,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "STREAMING::_DEACTIVATE_GAMEMODE_CONTENT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: named by the blind readers as out of order; no bracket; 0x143c1c340 -> 0x1413c69d0: entry=0x141580b20(pack,item), queues command {2,pack,item,requester} via 0x141fc2860 (the 0x7191 path queues 1); same (0x54C15720, item, 0) arguments as 0x7191/0x7A6B"
}
```
