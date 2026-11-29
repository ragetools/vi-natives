---
ns: VEHICLE
aliases: ["SET_WHEELIE_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_WHEELS_CAN_BREAK

```c
// 0x8FB505306D7A104C
void _SET_WHEELS_CAN_BREAK(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95440",
 "calls": 40,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_WHEELS_CAN_BREAK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_144a9b150: component FUN_144db7a10 dword +0x224 bit 4 (0xB48B sets bit 1 of the same word); toggled with SET_VEHICLE_STRONG on escort and heist vehicles; bracket SET_VOLUME_SCALE..STOP_BRINGING_VEHICLE_TO_HALT; meaning not read",
 "scripthook_vi_guess": "SET_WHEELIE_ENABLED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
