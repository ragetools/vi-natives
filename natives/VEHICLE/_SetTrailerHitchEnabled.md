---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_TRAILER_HITCH_ENABLED

```c
// 0x9FD6C1648663E139
void _SET_TRAILER_HITCH_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A914B0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TRAILER_HITCH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> global byte DAT_14a49ec90 only; callers duitractor / airport heist beside GET_VEHICLE_TRAILER_VEHICLE, door and interior entity-set changes; must sort between 0xE56DFA02B0C7B1A4 and SET_TRAIN_CRUISE_SPEED; meaning guessed"
}
```
