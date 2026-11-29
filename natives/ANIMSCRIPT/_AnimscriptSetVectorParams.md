---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _ANIMSCRIPT_SET_VECTOR_PARAMS

```c
// 0x25AB2756110D7FD8
void _ANIMSCRIPT_SET_VECTOR_PARAMS(Any* p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03182AB0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_ANIMSCRIPT_SET_VECTOR_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no lock; (animscript context, span ptr, count): FUN_144e58610 walks 0x20-byte entries (vector, index byte +0x10, flag byte +0x11) and calls FUN_144e58690(bank, idx, &vec, flag); only animscript program 0xED6778B1CA538829 calls it, paired with 0xC42E (floats)"
}
```
