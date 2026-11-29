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
 "estimate_evidence": "confidence:low: (ped) -> 145daae90: ped type byte 3, animal component 144fab120 +0x1a0 species hash is one of 0xC17BCA34/0x55352C6B/0x1E685F45/0x7FED1A0D (unresolved). OR-ed with GET_IS_PREDATOR, CE42 and 386E as one threat test"
}
```
