---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_RESERVED_AMBIENT_PEDS_LOADED

```c
// 0x84CF02E7B3799D9D
BOOL _HAS_RESERVED_AMBIENT_PEDS_LOADED();
```

## Return value

## Research
```json
{
 "rva": "0x03E89160",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PED::_HAS_RESERVED_AMBIENT_PEDS_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks a current key up in two hashed maps and returns whether the found record's +0x24 is non-zero; two scripts then query 0xD79087A1 on a member object. Subsystem not identified; earlier name kept."
}
```
