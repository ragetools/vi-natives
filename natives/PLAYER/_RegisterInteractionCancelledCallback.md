---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REGISTER_INTERACTION_CANCELLED_CALLBACK

```c
// 0x8A98AA610C184525
void _REGISTER_INTERACTION_CANCELLED_CALLBACK(int interaction, Any* callback);
```

## Parameters
* **interaction**:
* **callback**:

## Research
```json
{
 "rva": "0x04504BF0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the CPlayerAction (class 0xD5CBB7E8) and appends the delegate to its callback list +0x8e0 via the helper _REGISTER_INTERACTION_*_FROM_STRUCT use; called right after _REGISTER_INTERACTION_ON_TRIGGERED.",
 "estimate": "PLAYER::_REGISTER_INTERACTION_CANCELLED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, delegate) -> void: FUN_141914d40 resolves CPlayerAction (0xD5CBB7E8, FUN_1409e4c30) and FUN_141914db0 appends the delegate to its 12-byte list +0x8e0 (cap 16), like the other lists (+0x810 0x9F9B, +0x838 0x5223, +0x860 ON_TRIGGERED, +0x888 0x738C, +0x8b0 0x3E19, +0x908 0x40CF); registered beside ON_TRIGGERED; event word guessed, sorts before 0x3E19 (COMPLETION)"
}
```
