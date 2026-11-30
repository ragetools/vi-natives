---
ns: PHYSICS
aliases: ["_SCENE_OBJECT_DELETE"]
confidence: rage.tools exe-ghidra-medium
---
## _ROPE_DELETE

```c
// 0xCF5F787E2ABF6876
void _ROPE_DELETE(Any* rope);
```

## Parameters
* **rope**:

## Research
```json
{
 "rva": "0x044615F0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Resolves the handle with the rope resolver 14447f870 (shared with _ROPE_* natives), releases it through the rope manager 14ab6c900 (140160150) and zeroes the script handle; gangexecution deletes the rope returned by _ROPE_BREAK",
 "estimate": "UNKNOWN::_SCENE_OBJECT_DELETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&object handle): 14447f870 resolves a CObject (0x9CEC50B6=joaat CObject) with subtype word +0xc0==0xe, releases it through manager 14ab6c900 (140160150) and zeroes the handle; noun invented for the S bracket"
}
```
