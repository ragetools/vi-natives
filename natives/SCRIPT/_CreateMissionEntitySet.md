---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _CREATE_MISSION_ENTITY_SET

```c
// 0x4801FE7000EA8EFD
Any _CREATE_MISSION_ENTITY_SET();
```

## Return value

## Research
```json
{
 "rva": "0x03212CB0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_CREATE_MISSION_ENTITY_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Zero-arg factory: 143212d00 instantiates native script class 0xD896F48C41E9348F; two heist scripts create it lazily (if field == 0) after scope activation and call Method_1/2/3/4 on it. Noun is a guess."
}
```
