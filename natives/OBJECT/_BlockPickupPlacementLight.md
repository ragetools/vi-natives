---
ns: OBJECT
aliases: ["_BLOCK_PICKUP_OBJECT_LIGHT"]
confidence: rage.tools exe-ghidra-medium
---
## _BLOCK_PICKUP_PLACEMENT_LIGHT

```c
// 0xEE61E22EAF3EBCD7
void _BLOCK_PICKUP_PLACEMENT_LIGHT(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05E20",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(pickup/object, bool): for a pickup placement sets flag bit 0x2 at +0x24 of its light record, else resolves the object's pickup and sets +0x174=2 (block) / 0; scripts call it with 1 beside _SET_CARRIABLE_PICKUP_LIGHT(0). RDR2 official name in window fits behaviour and shape."
}
```
