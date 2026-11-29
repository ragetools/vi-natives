---
ns: PATH
confidence: rage.tools estimate low
---
## _SET_ROUTE_IN_GPS_SLOT_ENABLED

```c
// 0x6EE1E720B7892B16
void _SET_ROUTE_IN_GPS_SLOT_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15D80",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PATH::_SET_ROUTE_IN_GPS_SLOT_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot, BOOL): FUN_143c24050 gets the GPS manager (140936f40), the slot record (140936f20) and FUN_142a77f40 writes the byte +0x2fa48 of the slot; scripts guard it with 0xA6B3CD9B125884DC(slot); vocabulary of _STOP_ROUTE_IN_GPS_SLOT; meaning of the byte unknown"
}
```
