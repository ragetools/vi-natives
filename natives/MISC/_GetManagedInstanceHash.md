---
ns: MISC
aliases: ["GET_MAP_ZONE_TYPE"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_INSTANCE_HASH

```c
// 0xC4A38EA3C3ACF553
int _GET_MANAGED_INSTANCE_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84030",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_MANAGED_INSTANCE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates an int handle in pool DAT_14a922ec8 (the pool of 0x898283EB/0xAE754FE0) and returns the record's int at +0x48, else 0; gamemodes falls back to another field when 0."
}
```
