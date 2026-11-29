---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_RECOGNITION_BY_LAW_OF_PED_OUTFIT

```c
// 0x6D33F1CC8C1FB6A6
unsigned int _GET_RECOGNITION_BY_LAW_OF_PED_OUTFIT(Entity p0, int p1, int p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E873D0",
 "calls": 6,
 "arg_cells": 8,
 "return_cells": 1,
 "estimate": "LAW::_GET_RECOGNITION_BY_LAW_OF_PED_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 8 cells (ped, int, outfit collection, int, IS_LAW_INCIDENT_ACTIVE, ...) -> enum via 143eb0210/14236d300; script releases the collection with _RELEASE_OUTFIT_COLLECTION and treats 3 as a special value; pair of 10C3"
}
```
