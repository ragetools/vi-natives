---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_FISHING_REEL_INPUT

```c
// 0x790A5E6474E3089F
BOOL _GET_FISHING_REEL_INPUT(Ped p0, Vector3* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A83160",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, float*) -> bool: ped task tree +0x650 finds task type 0x1BB (14031fd00); flags +0x3C0 bit 0x40 gives +0x808, bit 0x80 gives -(+0x808); the fishing script calls it every frame next to TASK._GET_HOLD_TO_REEL_SETTING_ENABLED and branches on the value > 0 / < 0"
}
```
