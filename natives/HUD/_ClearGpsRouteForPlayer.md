---
ns: HUD
confidence: rage.tools estimate low
---
## _CLEAR_GPS_ROUTE_FOR_PLAYER

```c
// 0xC2195EB4C8D8B319
void _CLEAR_GPS_ROUTE_FOR_PLAYER(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445CAE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::_CLEAR_GPS_ROUTE_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, i64): thunk to 142b3c700 in the same manager; called next to GET_PLAYER_INDEX"
}
```
