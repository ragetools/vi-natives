---
ns: VEHICLE
aliases: ["_SET_VEHICLE_FORCE_LOCKED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_FOLLOWS_TRAFFIC_RULES

```c
// 0xE58DF7C6A242574A
void _SET_VEHICLE_FOLLOWS_TRAFFIC_RULES(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93360",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_FOLLOWS_TRAFFIC_RULES",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 0x2e (shared with SET_VEHICLE_WILL_TELL_OTHERS_TO_HURRY) +0x254 bit 5 = bool; one program sets 1 on two vehicles; noun guessed"
}
```
