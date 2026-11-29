---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_DONT_INTERRUPT_THIS_SCRIPT

```c
// 0x4B9F42360C260690
void _SET_DONT_INTERRUPT_THIS_SCRIPT(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8F0B0",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_DONT_INTERRUPT_THIS_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> current script thread (TLS+0x1478, state +0x344 != 7, +0x398 == 1), its 16-byte id +0x410 keys map 14a922d08 (stride 0x110), record +0x54 byte = bool; only partnerconversationvignette calls it; bracket forces SET_DONT_[B-Z]../SET_DOO[A-R]..; meaning of +0x54 unknown"
}
```
