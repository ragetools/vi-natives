---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HELI_AUTO_HOVER

```c
// 0x214452E3787C9FCD
void _SET_HELI_AUTO_HOVER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FBA0",
 "calls": 71,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HELI_AUTO_HOVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x13 (145299740) flag +0x10 bit4 stored inverted, notifies its listener with flag index 4; scripts call it right after SET_HELI_BLADES_FULL_SPEED and with TASK_HELI_MISSION; sorts in SET_HE[A..]..SET_HELI_BLADES_FULL_SPEED; meaning of the flag unknown"
}
```
