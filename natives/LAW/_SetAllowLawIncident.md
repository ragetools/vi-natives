---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ALLOW_LAW_INCIDENT

```c
// 0xA60F156AFF14261A
void _SET_ALLOW_LAW_INCIDENT(int incident, BOOL toggle);
```

## Parameters
* **incident**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E900B0",
 "calls": 136,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "resolves the incident (pool 0x14a02ceb8 by +0x2c2c); if active (+0x2b58==1) stores !toggle in bit 3 of +0xb240; ids come from _GET_WANTED_INCIDENT_FOR_PED, paired with SET_DISPATCH_COPS_FOR_PLAYER(incident,1) | third blind reading agrees: _SET_ALLOW_INCIDENT_LAW_RESPONSE"
}
```
