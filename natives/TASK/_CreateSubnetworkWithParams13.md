---
ns: TASK
confidence: rage.tools estimate low
---
## _CREATE_SUBNETWORK_WITH_PARAMS_13

```c
// 0xE977B07DE268D581
Any _CREATE_SUBNETWORK_WITH_PARAMS_13(int p0, Any p1, int p2, int p3, float p4, int p5, int p6, int p7, Vector3 p8, Vector3 p9, BOOL p10);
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
 "estimate": "TASK::_CREATE_SUBNETWORK_WITH_PARAMS_13",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e86770: returns 0 when arg 2 (the 0x6E04B883D77C49A1 object) is null, else builds a 0x140-byte payload (vtable 0x14669D580) from a copy of that object, 6 ints and two normalised quaternions (args 9-10), and wraps it with definition hash arg 1 and the bool (FUN_14172c920); the 13-cell overload of 0xE977B07BE268D581 (one hash byte differs); used with hash 0xA1D92518 in the fall behaviour"
}
```
