---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_ALL_SCRIPT_AREAS_OF_TYPE

```c
// 0xDF64CD687F057374
unsigned int _FIND_ALL_SCRIPT_AREAS_OF_TYPE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C18E50",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_FIND_ALL_SCRIPT_AREAS_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&int array) -> 145daa6d0: collects ids of kind 0x93 from registry 0x14ab5d180 (141bf2cb0 with callback 143c20ab0) into a script array and returns the count; callers pass each id to 0x0915253D05EC4541 (count) and 0xF4500707E601A433(id, i, ped, &out), both GET_SCRIPT_AREA_* neighbours; kind 0x93 unidentified"
}
```
