---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_MISSION_DISPATCH_ENABLED

```c
// 0xD7E57470B7F6F964
void _SET_MISSION_DISPATCH_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90C70",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_MISSION_DISPATCH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "143e95ff0 resolves the incident and, on a type-1 incident (+0x2b58), sets bit 43 of flags +0xb240; scripts set it when the player enters a volume and clear it later; meaning unread"
}
```
