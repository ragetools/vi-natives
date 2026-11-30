---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_SCRIPTED_LOCATION_ACTIVE

```c
// 0xD9CB15D99D119658
BOOL _IS_SCRIPTED_LOCATION_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8C600",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_SCRIPTED_LOCATION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> found in map 0x1498f80b8 (0x30-byte entries) then the location table lookup 142f04fe0; gamemodes stores the byte in a UI field and notifies on change"
}
```
