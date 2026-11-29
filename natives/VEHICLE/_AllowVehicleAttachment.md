---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ALLOW_VEHICLE_ATTACHMENT

```c
// 0x11ECF43F24F334C0
void _ALLOW_VEHICLE_ATTACHMENT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E8F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ALLOW_VEHICLE_ATTACHMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool): if 1438663c0(id) then 14388d920(id, bool), the attachment code next to the cargobob helpers (14388d450, 14388ced0); a script clears it after 0xA6EC0A6FABFA920B(veh,1); after 0x6442"
}
```
