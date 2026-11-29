---
ns: LAW
confidence: rage.tools estimate low
---
## _INSERT_DISPATCH_BLOCKING_SCRIPT_AREA

```c
// 0x428C3B6501DBFE54
int _INSERT_DISPATCH_BLOCKING_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E82680",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_INSERT_DISPATCH_BLOCKING_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> int: FUN_1413975d0 resolves the area, FUN_142f39440 takes the first free of the 0x20-byte slots at 0x1498f8290 and returns its index or -1; sibling 0xF7BD (_ADD_DISPATCH_SPAWN_BLOCKING_AREA, volume via 0x1415a98f0) fills the same slots, FUN_145baa100 resets them; scripts store the result after VI_GET_SCRIPT_AREA_BY_NAME"
}
```
