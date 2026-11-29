---
ns: MISC
confidence: rage.tools estimate low
---
## _START_ENTITY_SET_CAPTURE

```c
// 0x55BA386B4D608246
int _START_ENTITY_SET_CAPTURE();
```

## Return value

## Research
```json
{
 "rva": "0x03E92560",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_START_ENTITY_SET_CAPTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: allocates a 0xbd0f0-byte object (ctor 1438d2c50) into the list DAT_149dc5d20 with a rolling id mod 0x400 (+0xbd0c8) and returns it; 0xC8F5969A(entity, id) attaches entities, 0x25FB destroys it; sorts before START_SCRIPT_TIMER; what the object is was not found"
}
```
