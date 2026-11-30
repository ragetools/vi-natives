---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE

```c
// 0xEC17F3A2877D9F8F
BOOL _CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE();
```

## Return value

## Research
```json
{
 "rva": "0x044FCC90",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_CAN_PLAYER_VEHICLE_FOLLOW_GPS_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bool: local player's vehicle (+0x898) whose handling component passes vfunc +0x4B0; boats (type 9..11) need a non-zero GPS route point, others check player flags +0x3B58; script gates it with speed > 2 before an auto-drive style override"
}
```
