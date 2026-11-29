---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_PROOF

```c
// 0xF1A556FF345A1F7A
void _SET_VEHICLE_DAMAGE_PROOF(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92750",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DAMAGE_PROOF",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9e4e0: damage component 0x1 (144db7a10) settings struct +0x278..+0x298 copied, byte +0x279 = bool, applied by 140fb00b0; always called right after 0x09BC (byte +0x278) with 1 on the armoured-truck vehicles; sorts between 0x09BC and SET_VEHICLE_DAMAGE_SCALES"
}
```
