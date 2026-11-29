---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_LINKED_NAME_HASH

```c
// 0xB649EB465F68C63D
int _GET_DISCOVERABLE_LINKED_NAME_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C1AD50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_DISCOVERABLE_LINKED_NAME_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> hash: 143c1bfc0 looks the hash up in manager 14161fd90 table +0xe8 (count +0xf0) and returns its first dword; story000 compares it with GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY of the current weapon entity and prints the result as a HashString when they differ; meaning of the link not traced"
}
```
