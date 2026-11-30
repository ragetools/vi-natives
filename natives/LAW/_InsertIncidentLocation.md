---
ns: LAW
aliases: ["_INSERT_INCIDENT_DISPATCH_REQUEST"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INSERT_INCIDENT_LOCATION

```c
// 0x8575899695989DB0
int _INSERT_INCIDENT_LOCATION(int incident, Any* location);
```

## Parameters
* **incident**:
* **location**:

## Return value

## Research
```json
{
 "rva": "0x03E827B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Finds the incident (0x141397390), returns 0 if a stored point is within the minimum distance, else appends a 0x110 entry at +0x180 holding the struct's coords and returns a new serial; robbery scripts fill coords, 75.0, 2.0, 99, hash. | adjudicated (A)"
}
```
