---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_ALLOW_LAW_INCIDENT

```c
// 0xA60F156AFF14261A
void _SET_ALLOW_LAW_INCIDENT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E900B0",
 "calls": 136,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_ALLOW_LAW_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident, bool): FUN_141397390 resolves the incident; if +0x2b58 == 1, bit 3 of +0xb240 = !bool; the id comes from _GET_WANTED_INCIDENT_FOR_PED (0xC608) and the same id goes to SET_DISPATCH_COPS_FOR_PLAYER(inc,1) and 0x37C62CA51CFFFBFF; renamed because the first-pass _SET_ENABLE_ sorts after SET_DISPATCH_COPS_FOR_PLAYER (0x3E90440) and SET_CLOUD_SETTINGS_OVERRIDE (0x3E90240), whic"
}
```
