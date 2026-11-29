---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_NAMED_VEHICLE_STATE

```c
// 0x7DA10FE89C13A666
void _CLEAR_NAMED_VEHICLE_STATE(Entity p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A7FB30",
 "calls": 26,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_NAMED_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash, mode 0..2, int) -> component 144e9dbe0, 14006bd00 maps the hash to one of 64 named slots (map DAT_14763b510), 14006d920 applies it; scripts call (veh, hash, 0, 0) after 0xFC9D0AD97D30A03C(veh, hash) (HAS_ range) returned true; same slots read by 0x67AB7A0838693A63; bracket CLEAR_LAST_DRIVEN_VEHICLE..CLEAR_PED_LAST_WEAPON_DAMAGE"
}
```
