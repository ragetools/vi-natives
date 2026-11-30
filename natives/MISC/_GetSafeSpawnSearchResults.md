---
ns: MISC
aliases: ["_GET_SAFE_NODE_SEARCH_RESULTS"]
confidence: rage.tools estimate low
---
## _GET_SAFE_SPAWN_SEARCH_RESULTS

```c
// 0xC4E5FA0D5FF2E6A0
BOOL _GET_SAFE_SPAWN_SEARCH_RESULTS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445ECC0",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_SAFE_SPAWN_SEARCH_RESULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "(id,&array)->bool: finds the request by id (141549da0), copies its 0x50-stride result entries (+0x130, count +0x12c) into a script array; scripts check C64D first, release with BF7F on false, spawn at entry 0; noun guessed"
}
```
