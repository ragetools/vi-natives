---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_TIME

```c
// 0x9DE59DC1E06795F6
Hash _GET_FACTION_HOSTILITY_TIME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0AC50",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_HOSTILITY_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f9b0: dword +4 of the same faction record, written from _GET_SECONDS_SINCE_BASE_YEAR by another native and set to -1 by 0xC3939178; shared.cs uses a positive value as a timestamp."
}
```
