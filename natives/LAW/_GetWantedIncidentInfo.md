---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_INCIDENT_INFO

```c
// 0x0D1C6CB33404B6AE
BOOL _GET_WANTED_INCIDENT_INFO(int p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E881F0",
 "calls": 86,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(incident id, &struct, bool) -> bool: 141397390 incident, +0x2b58 == 1 (wanted), 1420a1600 fills the struct (+0xb260, position +0x2ad0, vfunc +0x98, +0x2b50, +0xb224, +0xb25c, +0xaca4, +0xb258, +0x2c48, +0xb144, +0xb268); fed by _GET_WANTED_INCIDENT_FOR_PED"
}
```
