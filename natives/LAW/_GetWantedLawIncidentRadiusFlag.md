---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_WANTED_LAW_INCIDENT_RADIUS_FLAG

```c
// 0x7889750644D82A6E
BOOL _GET_WANTED_LAW_INCIDENT_RADIUS_FLAG(int incident, BOOL includeInactive);
```

## Parameters
* **incident**:
* **includeInactive**:

## Return value

## Research
```json
{
 "rva": "0x03E884E0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same incident lookup as 0x0AD1, returns bit 7 of +0xB26F; scripts pass the result as the second argument of 0xCBFB (which picks the +0/+8 radius field). Meaning of the bit guessed. | third blind reading agrees: _GET_WANTED_LAW_INCIDENT_SEARCH_FLAG"
}
```
