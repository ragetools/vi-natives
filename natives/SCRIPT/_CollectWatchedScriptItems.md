---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _COLLECT_WATCHED_SCRIPT_ITEMS

```c
// 0x4566E7F729CA9638
int _COLLECT_WATCHED_SCRIPT_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x029CC170",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_COLLECT_WATCHED_SCRIPT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (type 0..8) -> count: 1410344e0 -> 141034510 on current thread +0x4b8 list[type]: walks pool[type] (DAT_14ab7f658, 149df7870.., key +0x10, +0x1d8 for type 4) keeping items whose key the script watches, stores them at +0x90, returns count +0x94; partners C148 (add key, 14124c9c0), 36A8 (remove key), 5C58 (fetch); called inside the delegate 50F5 registers; SCRIPT block 0x29cc is unso"
}
```
