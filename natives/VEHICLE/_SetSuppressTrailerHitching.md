---
ns: VEHICLE
aliases: ["_SET_TRAILER_HITCH_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_SUPPRESS_TRAILER_HITCHING

```c
// 0x9FD6C1648663E139
void _SET_SUPPRESS_TRAILER_HITCHING(BOOL p0);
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
 "estimate": "VEHICLE::_SET_SUPPRESS_TRAILER_HITCHING",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> stores global byte 14a49ec90 only; callers duitractor and airport heist set 1/0 beside SET_VEHICLE_DISABLE_TOWING and trailer/door changes; consumer not read, name a guess"
}
```
