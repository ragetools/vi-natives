---
ns: TASK
confidence: rage.tools estimate low
---
## _CREATE_ANIM_ITEM_NODE

```c
// 0xF4D1B81FBD5CBDE4
Any _CREATE_ANIM_ITEM_NODE(int p0, float p1, int p2, BOOL p3, BOOL p4, int p5);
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
 "rva": "0x04953110",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "TASK::_CREATE_ANIM_ITEM_NODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(anim item id, float, value, bool, bool, int) -> 141d005a0 builds a 0x80-byte node (vtable 14669c498) for the item with blend clamped to 1.0, values at +0x50..+0x73"
}
```
