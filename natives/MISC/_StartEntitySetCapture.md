---
ns: MISC
confidence: rage.tools estimate low
---
## _START_ENTITY_SET_CAPTURE

```c
// 0x55BA386B4D608246
Any _START_ENTITY_SET_CAPTURE();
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
 "estimate_evidence": "Allocates a 0xBD0F0-byte object (several identity transforms) into list 0x149DC5D20 with a rolling id mod 0x400 and returns the id; script stores id, then 0xC8F5969A(16 entity slots, id) fills it; 0x25FB destroys it. Purpose unread."
}
```
