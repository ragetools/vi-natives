---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_INTERACTION_CANCELLED_CALLBACK

```c
// 0x8A98AA610C184525
void _REGISTER_INTERACTION_CANCELLED_CALLBACK(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504BF0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_INTERACTION_CANCELLED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, delegate) -> void: FUN_141914d40 resolves CPlayerAction (0xD5CBB7E8, FUN_1409e4c30) and FUN_141914db0 appends the delegate to its 12-byte list +0x8e0 (cap 16), like the other lists (+0x810 0x9F9B, +0x838 0x5223, +0x860 ON_TRIGGERED, +0x888 0x738C, +0x8b0 0x3E19, +0x908 0x40CF); registered beside ON_TRIGGERED; event word guessed, sorts before 0x3E19 (COMPLETION)"
}
```
