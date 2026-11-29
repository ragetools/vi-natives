---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DOOR_HELD_SHUT

```c
// 0xF130C437FD58B580
void _SET_VEHICLE_DOOR_HELD_SHUT(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A92C80",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DOOR_HELD_SHUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, door index, bool) -> 144a9dee0 -> 144a9df30: door list component 144f1bf10 entry (14099b8c0), skipped if the door is broken (+0x58 bit 0x40000) or its info flag +0x18 bit0, then 14380c910 sets door flags +0x5c bits 4..6 to 2 (true) or 0; callers pass door 4 with 1 beside SET_VEHICLE_DOOR_SHUT, SET_VEHICLE_DOOR_LATCHED, SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF; between SET_VEHICL"
}
```
