---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_VALUES_FOR_KEY

```c
// 0x5B18E7A46F12F62E
Any _GET_SCRIPT_VALUES_FOR_KEY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87AB0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_VALUES_FOR_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the key up in a hashed map, takes its dword list and builds a per-thread script object of type 0xFB9ED3D410EDB0D9; scripts store the result and test it non-zero before building an array wrapper. Noun guessed."
}
```
