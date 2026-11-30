---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_FORCE_BOAT_SPEED

```c
// 0xE01AA75E6EB59490
void _SET_FORCE_BOAT_SPEED(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F730",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_FORCE_BOAT_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle,float): boat handling block (boat comp +0x170 or amphibious +0x1590) +0x444 = value, dirty bit 0x20 of +0x4a0; introboatchase passes 0 on the chase boat right after 0x0FD5071A3B9FCF98."
}
```
