---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_MANAGED_ARCHETYPE

```c
// 0xF56CB563EE229030
BOOL _IS_MANAGED_ARCHETYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8BF10",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_MANAGED_ARCHETYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (modelHash) -> bool: 140065fb0(0, hash) registry lookup, its +0x18 key binary-searched in the 40-byte table 0x14ab567f8 (count 0x14ab56800), returns entry byte +0x20; scripts filter model lists with it; what the table marks is unknown"
}
```
