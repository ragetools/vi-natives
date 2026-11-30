---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_INCIDENT_DISPATCH_ENABLED

```c
// 0x37C62CA51CFFFBFF
void _SET_INCIDENT_DISPATCH_ENABLED(int incident, BOOL toggle);
```

## Parameters
* **incident**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E90830",
 "calls": 83,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143e962c0 resolves the incident (141397390) and stores !toggle in bit 1 of byte +0x2c20; scripts pass _GET_WANTED_INCIDENT_FOR_PED with 1 beside _SET_CUSTOM_LAW_DISPATCH_RESPONSE and 0 in chase states | third blind reading agrees: _SET_INCIDENT_DISPATCH_ENABLED"
}
```
