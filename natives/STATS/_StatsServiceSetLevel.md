---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_SET_LEVEL

```c
// 0xA515C2FD7B30A88F
void _STATS_SERVICE_SET_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464DD0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SERVICE_SET_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 1456e3bc0(value, 1) -> 1409b15d0 posts message vtable 0x1463ecce0 {u32 value, byte 1} to the 0x14a922f98 queue; shared calls it only when p0->f_138 changes (0 on reset), the value x12's 0xB42B (_STATUS_SET_ACTIVE, next handler) also takes"
}
```
