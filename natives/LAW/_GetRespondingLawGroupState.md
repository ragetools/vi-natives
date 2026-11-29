---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_RESPONDING_LAW_GROUP_STATE

```c
// 0x13862361F7FDA81F
unsigned int _GET_RESPONDING_LAW_GROUP_STATE(Entity p0, int p1, BOOL p2, BOOL p3, BOOL p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E871C0",
 "calls": 38,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "LAW::_GET_RESPONDING_LAW_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, faction or jurisdiction hash, incidentActive, unused, bool, bool) -> 1 or 3: ped law component 144f68b80 (default jurisdiction +0xcc00), 142dc4350 search with game time, 3 when the found score >= threshold; callers test != 1; sibling of 0xB436/0x030E (1410aa230, 142dc4940); the model estimate's counts do not match the 1/3 return"
}
```
