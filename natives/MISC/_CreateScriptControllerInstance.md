---
ns: MISC
confidence: rage.tools estimate low
---
## _CREATE_SCRIPT_CONTROLLER_INSTANCE

```c
// 0xC0D92276715AAD62
Any _CREATE_SCRIPT_CONTROLLER_INSTANCE();
```

## Return value

## Research
```json
{
 "rva": "0x03212C60",
 "calls": 202,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_CREATE_SCRIPT_CONTROLLER_INSTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Zero-arg factory of script class 0x8CCF4AFB3C0D10F2. 202 sites create it lazily (if field == null) then fill a 3-cell settings struct (750/1000 ms, -1.0f); class purpose unresolved."
}
```
