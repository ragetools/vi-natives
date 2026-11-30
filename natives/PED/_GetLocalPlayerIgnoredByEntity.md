---
ns: PED
aliases: ["_GET_LOCAL_PLAYER_IS_IGNORED_BY_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_IGNORED_BY_ENTITY

```c
// 0x70F28D9770A7C5A7
Hash _GET_LOCAL_PLAYER_IGNORED_BY_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FFC00",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_LOCAL_PLAYER_IGNORED_BY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517ca0: entity record FUN_144ef6280(+0x9C), returns bit 31 of +0x2C (else of +0xB8); scripts set it with 0x4B82B05DFBDE3A99(entity, 1) when it reads != 1 (ganginitiation)"
}
```
