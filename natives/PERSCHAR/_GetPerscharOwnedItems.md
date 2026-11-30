---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_OWNED_ITEMS

```c
// 0xB2D3D1F420EDAE03
Any _GET_PERSCHAR_OWNED_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445E730",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_PERSCHAR_OWNED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "(character hash)->script u32 array (type 0xfb9ed...) filled by 142b21ab0 under the estate registry lock; shared/stunt scripts call it with _GET_PLAYER_CHARACTER_HASH and match entries; nouns guessed"
}
```
