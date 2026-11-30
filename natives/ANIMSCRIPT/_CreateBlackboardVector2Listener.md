---
ns: ANIMSCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _CREATE_BLACKBOARD_VECTOR2_LISTENER

```c
// 0x0644E68779ADDFB5
Any _CREATE_BLACKBOARD_VECTOR2_LISTENER(Any blackboard, Any key);
```

## Parameters
* **blackboard**:
* **key**:

## Return value

## Research
```json
{
 "rva": "0x02BB2BA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "same folded listener constructor as the bool/float/quaternion/vector listeners; the owning class reads the value as two floats from one cell; sorts between QUATERNION and VECTOR",
 "estimate": "ANIMSCRIPT::_CREATE_BLACKBOARD_VECTOR2_LISTENER",
 "estimate_confidence": "low",
 "estimate_evidence": "Same folded code as 9278. Registered with Method_26 (getter Method_10 +16); the owning class reads the value as two floats from one 8-byte cell (extract_bytes 0..4, 4..8 -> packed_vector_from_xyz(x,y,0))"
}
```
