---
ns: HUD
confidence: rage.tools estimate low
---
## _RESET_RADAR_GPS_FLAG

```c
// 0xB6FE1171701C7161
void _RESET_RADAR_GPS_FLAG(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11F60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_RESET_RADAR_GPS_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "(0 or 1): manager 147bc7e88 sub-object: 1 clears its byte +8, 0 clears byte +0, other values do nothing. One call with 1 before blip work; sits before _RESET_ROUTE_IN_GPS_SLOT; meaning guessed."
}
```
