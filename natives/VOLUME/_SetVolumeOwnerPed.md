---
ns: VOLUME
confidence: rage.tools estimate low
---
## _SET_VOLUME_OWNER_PED

```c
// 0xAA1583712AD20CFC
void _SET_VOLUME_OWNER_PED(int p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A95180",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VOLUME::_SET_VOLUME_OWNER_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume, ped, bool) -> 144a9b4c0: 140e49db0(volume) then, unless the ped's 144e23c00 record passes 144e23d10, 14266e1b0(volume, ped, bool); coastguardstealhelis calls it 4 times beside SET_PED_DEFENSIVE_AREA_VOLUME and _GET_PED_DEFENSIVE_VOLUME; bracket 0xD9EA..SET_VOLUME_ROTATION"
}
```
