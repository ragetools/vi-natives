---
ns: STREAMING
aliases: ["_CONFIGURE_STREAMING_FRUSTUM"]
confidence: rage.tools estimate low
---
## _CONFIGURE_FOCUS_FRUSTUM

```c
// 0xCA35EE86ED344EC8
void _CONFIGURE_FOCUS_FRUSTUM(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C067E0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_CONFIGURE_FOCUS_FRUSTUM",
 "estimate_confidence": "low",
 "estimate_evidence": "handle from 0x1901FB8088931194(pos, dir, far, near, ...) -> pool 141ab1580; jump table over mode 0..4 sets bytes +0x40/+0x41/+0x44/+0x46/+0x4c/+0x4d and +0x38 (500 or 0xffff); scripts call it right after creating the handle"
}
```
