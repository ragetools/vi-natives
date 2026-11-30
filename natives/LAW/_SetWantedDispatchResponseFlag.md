---
ns: LAW
aliases: ["_SET_WANTED_INCIDENT_RESPONSE_FLAG"]
confidence: rage.tools estimate low
---
## _SET_WANTED_DISPATCH_RESPONSE_FLAG

```c
// 0xDE3A98CC00C0AD3D
void _SET_WANTED_DISPATCH_RESPONSE_FLAG(int p0, BOOL p1);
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
 "estimate": "LAW::_SET_WANTED_DISPATCH_RESPONSE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "On a type-1 incident whose timer window (+0xb1b4/+0xb1b8) is valid, sets bit 39 of +0xb240 and, if toggle, bit 26; scripts call it after the escape time (0xF1DA) at a pursuit stage."
}
```
