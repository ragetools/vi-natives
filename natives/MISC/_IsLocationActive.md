---
ns: MISC
aliases: ["_IS_GANG_HOSTILITY_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_LOCATION_ACTIVE

```c
// 0xFB1B5082EDF64AA7
BOOL _IS_LOCATION_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0EC70",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_LOCATION_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(territory hash) -> byte +0 of the territory record (142afc390 via 142ace180), set by 0xC6C58556 and cleared by 0x22F9. Tested with 0x15EC0179 (a territory whose compounds 0x01A9 lists) and san4san. The noun is a guess."
}
```
