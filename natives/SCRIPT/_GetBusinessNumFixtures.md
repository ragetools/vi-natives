---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_BUSINESS_NUM_FIXTURES

```c
// 0x6A1E5D2F30F2398B
unsigned int _GET_BUSINESS_NUM_FIXTURES(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468EC0",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_BUSINESS_NUM_FIXTURES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14194df00: site by hash in DAT_14ab76980, then 14194df70 returns a u16 count per kind 0..16 (fields +0x28..+0x138); scripts loop index < count calling 969E"
}
```
