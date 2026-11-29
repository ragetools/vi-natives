---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ALL_SCRIPT_AREAS_DISABLED

```c
// 0x0888FECCDB7E6084
void _SET_ALL_SCRIPT_AREAS_DISABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A450",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_ALL_SCRIPT_AREAS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 143c1dc60 stores the byte 0x14751aa90 when it changes and marks 0x14ab76d38 dirty; the same byte gates 1406d6d00/1406d6d60, the remove/add of the hash set 0x14751aa70 used by 0x6C84 and 0xED7D (_DISABLE_SCRIPT_AREA estimate); scripts set 1 at mission start, 0 at cleanup; bracket REMOVE_MAP_STATE_REQUEST..SET_AREA_DATA_INT"
}
```
