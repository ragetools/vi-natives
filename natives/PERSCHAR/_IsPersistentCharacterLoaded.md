---
ns: PERSCHAR
aliases: ["_IS_PERSISTENT_CHARACTER_IN_ACTIVITY"]
confidence: rage.tools estimate low
---
## _IS_PERSISTENT_CHARACTER_LOADED

```c
// 0xCD0642905E055F22
BOOL _IS_PERSISTENT_CHARACTER_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1E70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_PERSISTENT_CHARACTER_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks a perschar info up by hash (FUN_144fcd1c0), then record +0x180 -> +0x38: +0xc0 != 0 && byte +0xcc (the running schedule entry). Sits after _IS_PERSISTENT_CHARACTER_DEAD; one gamemodes call returns 1 when true."
}
```
