---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _IS_DOOR_OPEN

```c
// 0x53E6C6D4AD58F0D5
BOOL _IS_DOOR_OPEN(Any p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD4040",
 "calls": 105,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "door lookup then abs(half +0xEA) >= 1.0 - threshold (same field IS_DOOR_CLOSED tests <0.005); thresholds 0.1/0.9/0.5/0.01 in scripts; handler sits right after IS_DOOR_CLOSED (bracket unordered: IS_AIM_CAM_ACTIVE at 0x3CD4100 is out of order)"
}
```
