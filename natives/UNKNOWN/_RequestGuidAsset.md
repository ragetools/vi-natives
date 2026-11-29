---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _REQUEST_GUID_ASSET

```c
// 0x87B39BF60F47B847
Any _REQUEST_GUID_ASSET(Any* p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044606B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "UNKNOWN::_REQUEST_GUID_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&Guid, int) -> u64 id: 145c72f10 hashes the Guid (145335670, 145258970) and registers through 141c3a280/141ebb070; script uses it instead of 0x739CE144D3B98AE5(&Guid) when flag 0x08000000 is set and looks the id up later; meaning guessed"
}
```
