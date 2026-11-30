---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _INSERT_DISPATCH_BLOCKING_SCRIPT_AREA

```c
// 0x428C3B6501DBFE54
int _INSERT_DISPATCH_BLOCKING_SCRIPT_AREA(int area);
```

## Parameters
* **area**:

## Return value

## Research
```json
{
 "rva": "0x03E82680",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(script area) -> int: resolves the area (0x1413975d0, the script area resolver), takes the first free of 16 0x20-byte slots at 0x1498f8290 (dispatch blocking store, as _INSERT_DISPATCH_BLOCKING_SPHERE) and returns its index or -1; scripts pass _TAG_GET_AREA",
 "estimate": "LAW::_INSERT_DISPATCH_BLOCKING_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id) -> int: FUN_1413975d0 resolves the area, FUN_142f39440 takes the first free of the 0x20-byte slots at 0x1498f8290 and returns its index or -1; sibling 0xF7BD (_ADD_DISPATCH_SPAWN_BLOCKING_AREA, volume via 0x1415a98f0) fills the same slots, FUN_145baa100 resets them; scripts store the result after VI_GET_SCRIPT_AREA_BY_NAME"
}
```
