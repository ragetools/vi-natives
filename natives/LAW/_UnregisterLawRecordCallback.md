---
ns: LAW
confidence: rage.tools estimate low
---
## _UNREGISTER_LAW_RECORD_CALLBACK

```c
// 0xC97EB5637561E5B9
void _UNREGISTER_LAW_RECORD_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_UNREGISTER_LAW_RECORD_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1b5f0 finds the delegate in callback map 0x147bdbbb0 (400-byte entries) and removes it from list 0; shared.cs removes the same func_02B5A8 that 0xCF65 registered."
}
```
