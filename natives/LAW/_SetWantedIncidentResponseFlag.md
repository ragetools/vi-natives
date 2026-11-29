---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_INCIDENT_RESPONSE_FLAG

```c
// 0xDE3A98CC00C0AD3D
void _SET_WANTED_INCIDENT_RESPONSE_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91BD0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_INCIDENT_RESPONSE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): FUN_141397390 wanted incident, type +0x2b58==1, gate 1452dd4c0(+0xb1b4,+0xb1b8), then 142f47c80 sets +0xb240 bit 39 and, if bool, bit 26; effective run SET_TIME_SCALE..SET_WEATHER_* (both packet bounds misnamed: _SET_CUSTOM_LAW_DISPATCH_RESPONSE and SET_CURR_WEATHER_STATE are out of order); what the bits mean is open"
}
```
