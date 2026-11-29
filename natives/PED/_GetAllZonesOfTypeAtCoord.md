---
ns: PED
confidence: rage.tools estimate low
---
## _GET_ALL_ZONES_OF_TYPE_AT_COORD

```c
// 0x5741C9BD35C97D02
void _GET_ALL_ZONES_OF_TYPE_AT_COORD(Vector3 p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BCA550",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_GET_ALL_ZONES_OF_TYPE_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (pos, type hash, &array): FUN_144bebe60 walks the table DAT_14a9ec5a8 (count DAT_14a9ec5a4), point test vfunc +0x40, matches the type, appends results (FUN_144fb8980); called four times with types 0x8D920BBE, 0xBC6892D8, 0xFF7121C9, 0x7F8BAC0C at a point below the water height; noun is a placeholder"
}
```
