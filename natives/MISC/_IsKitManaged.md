---
ns: MISC
aliases: ["_IS_MANAGED_ARCHETYPE"]
confidence: rage.tools estimate low
---
## _IS_KIT_MANAGED

```c
// 0xF56CB563EE229030
BOOL _IS_KIT_MANAGED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8BF10",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_KIT_MANAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "(kit hash) -> registry lookup (shared with _DOES_KIT_EXIST), its +0x18 key binary-searched in the 40-byte table 0x14ab567f8, returns entry byte +0x20; scripts skip such kits when copying included kits into outfits"
}
```
