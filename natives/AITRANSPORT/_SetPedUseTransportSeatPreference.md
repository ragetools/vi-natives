---
ns: AITRANSPORT
confidence: rage.tools estimate medium
---
## _SET_PED_USE_TRANSPORT_SEAT_PREFERENCE

```c
// 0x8D7698A948F860B3
void _SET_PED_USE_TRANSPORT_SEAT_PREFERENCE(Entity p0, Entity p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04BF9090",
 "calls": 293,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "AITRANSPORT::_SET_PED_USE_TRANSPORT_SEAT_PREFERENCE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_PED_INTO_VEHICLE < SET_PED_IS_DRUNK < SET_PED_OFF_TRANSPORT_SEAT < SET_PLAYER_ANGRY < SET_PED_USE_TRANSPORT_SEAT_PREFERENCE < SET_PORTAL_SETTINGS_OVERRIDE < SET_POSITION_FOR_NULL_CONV_PED < SET_SIREN_BYPASS_MP_DRIVER_CHECK < SET_SIREN_WITH_NO_DRIVER; "
}
```
