---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_DANGEROUS_ANIMAL

```c
// 0x78CFC908AAEA8DE0
BOOL _GET_IS_DANGEROUS_ANIMAL(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B2B0",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_DANGEROUS_ANIMAL",
 "estimate_confidence": "low",
 "estimate_evidence": "Ped (type 3) -> animal component +0x1a0 species hash in {0xC17BCA34,0x55352C6B,0x1E685F45,0x7FED1A0D}. OR-ed with GET_IS_PREDATOR and 0x386E as a threat test; backseatholdup tests it before GET_IS_ANIMAL; species set unresolved."
}
```
