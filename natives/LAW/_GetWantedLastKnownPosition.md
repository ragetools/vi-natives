---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_WANTED_LAST_KNOWN_POSITION

```c
// 0x0AD17D3FEACC4526
Vector3 _GET_WANTED_LAST_KNOWN_POSITION(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E88470",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "LAW::_GET_WANTED_LAST_KNOWN_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool) -> vector: wanted incident +0x2ad0, zero when the bool is false and vfunc +0x88 says so; scripts measure distance to it (<= 75); the model estimate fits the bracket after the INCIDENT_* rows"
}
```
