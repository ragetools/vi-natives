---
ns: STREAMING
confidence: rage.tools estimate low
---
## _LOAD_ASSET

```c
// 0x739CE144D3B98AE5
Any _LOAD_ASSET(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04460710",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_LOAD_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ptr to 16-byte asset ref) -> 64-bit request key: 145335670 turns the ref into an id, the key is mixed from it and 141c3a280 inserts it in request table 147bd7930 (0x910-byte slots); shared.cs requests one per item and reads the result entity through 0x6831EE4F62630BBA; keyed twin 0x87B39BF60F47B847 sorts just before (X_SUFFIX < X), releases are 0xE42A/0xA60E; the noun is a guess; "
}
```
