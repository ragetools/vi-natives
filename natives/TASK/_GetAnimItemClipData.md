---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_ANIM_ITEM_CLIP_DATA

```c
// 0xA811ABDA63DACBFC
BOOL _GET_ANIM_ITEM_CLIP_DATA(int p0, Any* p1, Any* p2, Vector3* p3, Entity p4, Any* p5);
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
 "rva": "0x04952CC0",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "FUN_14584c1b0 finds the item by hash in the store (FUN_1400ff260 binary search), requires type DAT_146da6f90, outputs dict hash (+0x14), clip hash (+0x18), byte+0x35*0.005 (phase), byte+0x36*0.05 (41 -> -1.0), byte+0x37*0.05 (rate), flags (vtable+0x1F0 = byte +0x2C) and returns true; script calls SetClip('clip' 0xE71BD32A, dict, clip), SetFloat('phase' 0xA27F482B, ...), SetFloat('ClipRate' 0x2770B939, ...)"
}
```
