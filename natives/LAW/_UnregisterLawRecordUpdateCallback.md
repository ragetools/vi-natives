---
ns: LAW
aliases: ["UNREGISTER_SCRIPT_DATA_BLOCK"]
confidence: rage.tools estimate low
---
## _UNREGISTER_LAW_RECORD_UPDATE_CALLBACK

```c
// 0x931FB9A64F52A3C5
void _UNREGISTER_LAW_RECORD_UPDATE_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B590",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_UNREGISTER_LAW_RECORD_UPDATE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1b5e0: the list-1 twin of 0xC97E over the same callback map 0x147bdbbb0; shared.cs removes func_511F7A, the delegate 0x2979 registered."
}
```
