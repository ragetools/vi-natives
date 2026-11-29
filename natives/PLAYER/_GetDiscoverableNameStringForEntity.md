---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_DISCOVERABLE_NAME_STRING_FOR_ENTITY

```c
// 0x08B4C7DCDAD55422
Any _GET_DISCOVERABLE_NAME_STRING_FOR_ENTITY(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1ADC0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_DISCOVERABLE_NAME_STRING_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool) -> string: 143c1bec0 resolves the entity, asks manager 14161fd90 (same as 0xB649) via 142846180 to build a string and returns it as a script string (1417593b0); scripts pass it as text to a formatter; noun from the shared manager only"
}
```
