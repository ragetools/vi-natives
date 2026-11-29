---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_WANTED_INCIDENT_OUTER_RADIUS

```c
// 0xCBFBC5628262AF10
float _GET_WANTED_INCIDENT_OUTER_RADIUS(int p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E882B0",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_GET_WANTED_INCIDENT_OUTER_RADIUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (config key, byte, bool, bool) -> float, same argument shape as 0x920A; callee 145dc3930 unreadable (Ghidra I/O error, retried); used with blips, BLIP_ADD_MODIFIER and volumes; the name only fills the slot between INFO and SEARCH_RADIUS"
}
```
