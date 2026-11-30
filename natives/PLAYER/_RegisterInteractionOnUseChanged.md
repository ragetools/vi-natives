---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REGISTER_INTERACTION_ON_USE_CHANGED

```c
// 0x738CECCD5D3E098C
void _REGISTER_INTERACTION_ON_USE_CHANGED(int interaction, Any* callback);
```

## Parameters
* **interaction**:
* **callback**:

## Research
```json
{
 "rva": "0x04504F60",
 "calls": 42,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1459939b0 appends the delegate to callback list +0x888 of the class-0xD5CBB7E8 interaction (FUN_145993a50, shared with _REGISTER_INTERACTION_END_CALLBACK); 42 calls next to _REGISTER_INTERACTION_ON_TRIGGERED.",
 "estimate": "PLAYER::_REGISTER_INTERACTION_ON_USE_CHANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction handle, delegate): FUN_1459939b0 appends the callback to list +0x888/+0x88C (FUN_145993a50) of the class-0xD5CBB7E8 object; callbacks seen forward a fixed 0/1 or an index to script state; event unknown, word chosen to keep 9F9B < 738C < 5223 (suggest 5223 = _REGISTER_INTERACTION_ON_USE_END)"
}
```
