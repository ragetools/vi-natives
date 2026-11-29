---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_TABLE_INDEX_OF_HASH

```c
// 0x78C1E91A6EC215A7
int _GET_TABLE_INDEX_OF_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F4B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_TABLE_INDEX_OF_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> int16 index from the sorted (hash, index) table 147bd5a28 (count 147bd5a30, beside the estate table 147bd5a40), -1 if absent; one call boxes it as a script type; meaning unknown"
}
```
