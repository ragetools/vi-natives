---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_ASSOCIATED_HASH

```c
// 0x091F78A6E0F81670
int _COLLECTABLE_GET_ASSOCIATED_HASH(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCECE0",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_ASSOCIATED_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "14208dee0 resolves the collectable definition (14154f340, shared with _COLLECTABLE_GET_CATEGORY) and returns its hash at +0x48; scripts pass the result to 0x44726F38EDF74992(entity, hash) on the spawned object."
}
```
