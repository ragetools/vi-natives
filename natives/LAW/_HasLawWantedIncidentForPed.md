---
ns: LAW
confidence: rage.tools estimate low
---
## _HAS_LAW_WANTED_INCIDENT_FOR_PED

```c
// 0xF0A0B942B6F71A39
BOOL _HAS_LAW_WANTED_INCIDENT_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E88F40",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_HAS_LAW_WANTED_INCIDENT_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, lawHash; 0 = default jurisdiction) -> bool: 1409ddf10 picks the incident slot of the ped for the faction, 1452fb8a0(id,1) then incident vfunc +0x88; shared func_420FE7 calls it with \"law\" (0x11CA4541) right before _GET_WANTED_INCIDENT_FOR_PED; what vfunc +0x88 tests is not read"
}
```
