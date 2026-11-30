---
ns: TASK
confidence: rage.tools estimate low
---
## _CREATE_ANIM_CLIP_NODE

```c
// 0xBEE6BB07F211EB2A
Any _CREATE_ANIM_CLIP_NODE(Hash p0, float p1, int p2, int p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04952E40",
 "calls": 3,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "TASK::_CREATE_ANIM_CLIP_NODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, 4 values, bool) -> 14172c8a0 allocates a 0x50-byte node (vtable 14669b950) storing the values at +0x2c..+0x3c and wraps it with the hash via 14172c920 (shared with 0x2D63's node wrapper)"
}
```
