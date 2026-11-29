---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_DISPATCH_BLOCKED_FOR_INCIDENT

```c
// 0xC728BBA9810D5D01
void _SET_DISPATCH_BLOCKED_FOR_INCIDENT(int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03E90380",
 "calls": 39,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_SET_DISPATCH_BLOCKED_FOR_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, mask, set, force): FUN_143e96790 resolves the incident; unless force, returns when vfunc +0x88 is true; then sets or clears the mask in byte +0x114 of the incident sub-object +0x2ab8 (index +0x104 >= 0); scripts pass masks 8 and 16; the same sub-object 0x40EE tests for blocked spawn positions; word from the model; before SET_DISPATCH_COPS_FOR_PLAYER"
}
```
