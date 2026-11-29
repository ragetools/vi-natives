---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_STATE

```c
// 0x5F456E2725862BDD
unsigned int _TAG_GET_STATE(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467920",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, type) -> u16: 144472680 -> 142a19040: only for type 0x34D90761 (ped), finds the tag in the current script record's sorted ped list (+0x100, count +0x108, 0x20-byte entries) and returns the u16 at entry +0x18; native.cs wraps it as f(tag) = X(tag, ped); field meaning unread"
}
```
