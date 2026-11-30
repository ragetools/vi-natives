---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_TRY_GET_TRANSFORM

```c
// 0x425D8DB2F85D0FDD
BOOL _TAG_TRY_GET_TRANSFORM(Hash tagName, Hash scope, Vector3* outPosition, Vector3* outRotation);
```

## Parameters
* **tagName**:
* **scope**:
* **outPosition**:
* **outRotation**:

## Return value

## Research
```json
{
 "rva": "0x04468620",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "14446edd0 calls 141ac0d90, the core _TAG_GET_TRANSFORM wraps (dispatch on every record type), with the thread scope; writes position and rotation through two pointers; scripts call (tag, Hash(\"intro\"), &pos, &rot) and use pos when true",
 "estimate": "SCRIPT::_TAG_TRY_GET_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446edd0 calls 141ac0d90, the same core TAG_GET_TRANSFORM (141ac0b80) wraps: dispatch on every record type, writes position and rotation through the two pointers, returns bool; a second wrapper of the same lookup, so the word that distinguishes it is a guess"
}
```
