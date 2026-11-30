---
ns: LAW
aliases: ["_GET_WANTED_LAST_KNOWN_POSITION"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_WANTED_LAW_INCIDENT_POSITION

```c
// 0x0AD17D3FEACC4526
Vector3 _GET_WANTED_LAW_INCIDENT_POSITION(int incident, BOOL includeInactive);
```

## Parameters
* **incident**:
* **includeInactive**:

## Return value

## Research
```json
{
 "rva": "0x03E88470",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "Finds the wanted incident by id, returns its vector at +0x2AD0 (zero if state != 1 or, without the flag, vfunc +0x88 says so); scripts pass _GET_WANTED_INCIDENT_FOR_PED and compare distance to it with _GET_WANTED_INCIDENT_RADIUS.",
 "estimate": "LAW::_GET_WANTED_LAST_KNOWN_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool) -> vector: wanted incident +0x2ad0, zero when the bool is false and vfunc +0x88 says so; scripts measure distance to it (<= 75); the model estimate fits the bracket after the INCIDENT_* rows"
}
```
