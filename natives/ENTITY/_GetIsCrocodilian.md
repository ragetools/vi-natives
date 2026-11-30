---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_CROCODILIAN

```c
// 0x386EFFA38B75F0DE
BOOL _GET_IS_CROCODILIAN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B250",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CROCODILIAN",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped (type byte 3) -> animal component (144fab120) +0x1a0 species hash == 0xDBB420EB (one species). Scripts OR it with GET_IS_PREDATOR, 0x78CF and 0xCE42 as one threatening-animal test; species name guessed (gator/croc)."
}
```
