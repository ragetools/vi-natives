---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _ROPE_RELEASE_FROM_END

```c
// 0x32616B30FE2E8248
void _ROPE_RELEASE_FROM_END(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04461AE0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(rope, int end): collects the attachments whose vertex byte +0xfc is 0 (end 0) or vertex count +0x14 minus 1 (other end) and releases each with 145e6dd30; kidnap script calls (rope, 1) and then attaches anew with 0xF5DC"
}
```
