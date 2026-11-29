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
 "estimate_evidence": "confidence:low: () -> bool: 143eaeb90 calls 1417f9690() then 1433482e0(result); no call site and no neighbour proof; the name is the earlier estimate kept because nothing contradicts it"
}
```
