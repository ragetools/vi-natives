---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_DISPATCH_ALWAYS_FOR_INCIDENT

```c
// 0xC62EB7180D2D9B96
void _SET_DISPATCH_ALWAYS_FOR_INCIDENT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E902E0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_DISPATCH_ALWAYS_FOR_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool) -> void: 143e96840 sets bit 60 of the incident flags +0xb240 on a type-1 incident (+0x2b58); scripts set it with REPORT_POLICE_SPOTTED_PLAYER and 0x37C6 / 0xD832 on the player's incident; meaning unread; between 0x8A31 (bit 6 of +0xb272) and 0x4095"
}
```
