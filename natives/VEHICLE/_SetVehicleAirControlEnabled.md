---
ns: VEHICLE
aliases: ["SET_VEHICLE_ACTIVE_DURING_PLAYBACK"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_AIR_CONTROL_ENABLED

```c
// 0xCEE10C4718B0D4AD
void _SET_VEHICLE_AIR_CONTROL_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91AE0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_AIR_CONTROL_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> vehicle component 0xc (144ec2d10) byte +0x14d = bool; callers near IS_CONTROL_PRESSED / IS_CONTROL_RELEASED in player-driving scripts; sorts before _SET_VEHICLE_ALARM_TIME; meaning guessed",
 "scripthook_vi_guess": "SET_VEHICLE_ACTIVE_DURING_PLAYBACK",
 "scripthook_vi_confidence": "inferred-medium"
}
```
