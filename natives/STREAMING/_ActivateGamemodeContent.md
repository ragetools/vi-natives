---
ns: STREAMING
confidence: rage.tools estimate medium
---
## _ACTIVATE_GAMEMODE_CONTENT

```c
// 0x7191C011FD1040FD
BOOL _ACTIVATE_GAMEMODE_CONTENT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1A050",
 "calls": 657,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "STREAMING::_ACTIVATE_GAMEMODE_CONTENT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: named by the blind readers as out of order; no bracket; 0x143c1e150 -> 0x1413c6ad0: entry=0x141580b20(pack,item), queues command {1,pack,item,requester} via 0x141fc2860 (requester default 0xE7A8CDF1 = script); called only after 0x7A6B returned 0; items are general_optimization_*, postfx_drug_cokegood, club_deal, script_taxi under pack americasstory000"
}
```
