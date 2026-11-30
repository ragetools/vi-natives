---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_APPEARANCE_STATE

```c
// 0x191D55E268D66BAE
int _GET_ENTITY_APPEARANCE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09A00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ENTITY_APPEARANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c30cd0 reads dword +0x4c of component 145162130, the field setter 0x03281C279D719709 writes; storyhubs compare it with a stored hash and call that setter when it differs."
}
```
