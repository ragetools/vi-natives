---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SOUNDS_ENABLED

```c
// 0x1B9107B9A2DDFF65
void _SET_VEHICLE_SOUNDS_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94780",
 "calls": 378,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SOUNDS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_141cd18d0 -> FUN_1419b8030(component slot 0x1c, reason 4, bool, 1): reason-bitset toggle that queues enable/disable work; the vehicle script-config applier FUN_1429f30d0 calls it for config byte +0x3f beside SET_VEHICLE_IS_CONSIDERED_BY_PLAYER (+0x3e), SET_VEHICLE_INFLUENCES_WANTED_LEVEL (+0x41) and SET_VEHICLE_STRONG (+0x42); SET_VEHICLE_SEARCHLIGHT toggles "
}
```
