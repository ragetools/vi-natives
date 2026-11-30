---
ns: OBJECT
aliases: ["_REGISTER_ON_DOOR_RATIO_CHANGED"]
confidence: rage.tools exe-ghidra-medium
---
## _REGISTER_ON_DOOR_OPEN_RATIO_CHANGED

```c
// 0x313A665390F9BECD
void _REGISTER_ON_DOOR_OPEN_RATIO_CHANGED(Any door, Any callback);
```

## Parameters
* **door**:
* **callback**:

## Research
```json
{
 "rva": "0x03CD5A50",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(door, delegate): door callback machinery, counter +0x25, list 0x147c229a8; callbacks get (door, float, float) and test abs(ratio) near 1; pairs with _UNREGISTER_DOOR_OPEN_RATIO_HANDLER.",
 "estimate": "OBJECT::_REGISTER_ON_DOOR_RATIO_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, delegate) -> FUN_142c164f0, list 0x147c22a00/10; callback (..., door, float, float) checks abs(ratio) near 1 (door fully open); order forced as for 0xF095"
}
```
