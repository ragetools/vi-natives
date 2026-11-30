---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_ACTIVATE

```c
// 0xDB9375109C264048
Hash _CONDITION_ACTIVATE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF5A0",
 "calls": 860,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_ACTIVATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a 3-cell struct {hash,...}, registers the hash in sorted table 0x149df7a18 and active hash set 0x149df7a28 with owner value; 860 calls as if(!D0D3(h)) DB93({h}). Noun unresolved."
}
```
