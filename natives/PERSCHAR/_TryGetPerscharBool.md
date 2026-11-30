---
ns: PERSCHAR
aliases: ["_TRY_GET_CHARACTER_MEMORY_BOOL"]
confidence: rage.tools estimate low
---
## _TRY_GET_PERSCHAR_BOOL

```c
// 0xBA3C26DCA234FADA
BOOL _TRY_GET_PERSCHAR_BOOL(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFA370",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_TRY_GET_PERSCHAR_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash, &out) -> bool: 142f736a0(a, b, type 0) on the two-level hash map DAT_147efe980/988, writes the stored value and returns found; scripts pass the player's perschar info hash and test the value as a flag"
}
```
