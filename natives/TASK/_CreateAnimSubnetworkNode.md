---
ns: TASK
aliases: ["_CREATE_SUBNETWORK_WITH_PARAMS_13"]
confidence: rage.tools estimate low
---
## _CREATE_ANIM_SUBNETWORK_NODE

```c
// 0xE977B07DE268D581
Any _CREATE_ANIM_SUBNETWORK_NODE(int p0, Any p1, int p2, int p3, float p4, int p5, int p6, int p7, Vector3 p8, Vector3 p9, BOOL p10);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Return value

## Research
```json
{
 "rva": "0x04952EF0",
 "calls": 1,
 "arg_cells": 13,
 "return_cells": 1,
 "estimate": "TASK::_CREATE_ANIM_SUBNETWORK_NODE",
 "estimate_confidence": "low",
 "estimate_evidence": "145e86770: null when the 0x6E04 object arg is null, else builds a 0x140-byte node (vtable 14669d580) from a copy of it, ints and two normalised quaternions; 13-cell overload of 0xE977B07B"
}
```
