---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_ENTITY_ALLOWED_BY_GUID

```c
// 0x4CA90C91B5999C20
BOOL _IS_ENTITY_ALLOWED_BY_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88C50",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_ENTITY_ALLOWED_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 16-byte GUID -> GUID map DAT_14a922c08 record -> 142b2fff0: true unless the record's compound (+0x64, flags +0x68/+0x69, 142affaf0) blocks it; callers build System.Guid constants, then spawn"
}
```
