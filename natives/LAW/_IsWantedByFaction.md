---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_WANTED_BY_FACTION

```c
// 0xF700889224CEC3F4
BOOL _IS_WANTED_BY_FACTION(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C750",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_IS_WANTED_BY_FACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, faction hash, bool): 1409ddf10 finds the law record of (ped, faction), 1452fb8a0 checks its incident in pool DAT_14a02ceb8 (flag +0xb244 bit 1 unless the bool); called with PLAYER_PED_ID and a faction; bracket unordered"
}
```
