---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DIRT_TYPE_HASHES

```c
// 0x38363B4EA1F48A64
Any _GET_DIRT_TYPE_HASHES();
```

## Return value

## Research
```json
{
 "rva": "0x03E85240",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_DIRT_TYPE_HASHES",
 "estimate_confidence": "low",
 "estimate_evidence": "No args; builds a HashString[] (type 0xFB9ED3D410EDB0D9) from a list keyed by the local player's character record (+0x348); scripts call it after _GET_PED_WETNESS_AMOUNT>=0.5 / SET_PED_WETNESS_HEIGHT and foreach the entries. Noun is a guess."
}
```
