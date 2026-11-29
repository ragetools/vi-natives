---
ns: STREAMING
confidence: rage.tools estimate low
---
## _CONFIGURE_STREAMING_FRUSTUM

```c
// 0xCA35EE86ED344EC8
void _CONFIGURE_STREAMING_FRUSTUM(Any p0, int p1);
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
 "estimate": "STREAMING::_CONFIGURE_STREAMING_FRUSTUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, mode 0..4) -> 1422003a0: pool 141ab1580 (DAT_14712b5f0, id +0xc18); a jump table sets bytes +0x40/+0x41/+0x44/+0x46/+0x4d and +0x38 (500). Handle from 0x1901FB8088931194(pos, dir, fov, near, far); switchscenes, CLEAR_HD_AREA nearby. Noun guessed"
}
```
