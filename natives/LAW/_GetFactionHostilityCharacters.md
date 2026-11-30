---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_FACTION_HOSTILITY_CHARACTERS

```c
// 0x6FE0A6811EB17395
BOOL _GET_FACTION_HOSTILITY_CHARACTERS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0ABF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "LAW::_GET_FACTION_HOSTILITY_CHARACTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f9c0: byte +8 of the same faction record; shared.cs masks it with a bit for the current player character (lucia/jason)."
}
```
