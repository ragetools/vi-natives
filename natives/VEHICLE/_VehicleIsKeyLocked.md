---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _VEHICLE_IS_KEY_LOCKED

```c
// 0x4ED3FB8C7EAA94AF
BOOL _VEHICLE_IS_KEY_LOCKED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96D60",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_VEHICLE_IS_KEY_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 145e8b2c0: component 0x12 (1450572a0) byte +0x11 & 0x30, i.e. bits 12 or 13 of the flags +0x10 whose bit 13 0xE0EF (low _SET_VEHICLE_NEEDS_KEYS) sets; scripts refuse an action (code 18) when it is true and the switch partner is active; bracket USE_WAYPOINT..VEHICLE_WAYPOINT"
}
```
