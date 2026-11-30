---
ns: SCRIPT
aliases: ["_IS_ENTITY_ALLOWED_BY_GUID"]
confidence: rage.tools estimate low
---
## _IS_ENABLED_FOR_GUID

```c
// 0x4CA90C91B5999C20
BOOL _IS_ENABLED_FOR_GUID(Entity p0);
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
 "estimate": "SCRIPT::_IS_ENABLED_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "16-byte GUID -> GUID map DAT_14a922c08 record, true unless its +0x64 compound/flags (+0x68/+0x69) block it; callers build System.Guid constants then start a new GUID-keyed job"
}
```
