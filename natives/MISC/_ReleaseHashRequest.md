---
ns: MISC
confidence: rage.tools estimate low
---
## _RELEASE_HASH_REQUEST

```c
// 0x3CFD57A79D6877CE
void _RELEASE_HASH_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EE00",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_HASH_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): removes the hash from the map of singleton 0x14856e340 (143348270 -> 143347050); scripts call it only when 0x53E6 is true; pair of 0x53E6 and the request 0x5F1FCCF0AE7A57DB"
}
```
