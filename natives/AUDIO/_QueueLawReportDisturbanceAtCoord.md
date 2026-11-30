---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_DISTURBANCE_AT_COORD

```c
// 0xD9C01B4B8F539DCA
BOOL _QUEUE_LAW_REPORT_DISTURBANCE_AT_COORD(Ped p0, Vector3 p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF76B0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_DISTURBANCE_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "switch on kind 1..6 builds one of six report records (142469470..142469830) from coords, hash and ped and posts it via 140365c60 to the report queue"
}
```
