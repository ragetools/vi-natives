---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_REAL_ESTATE_ACTIVATION_HASHES

```c
// 0x5113626BDE76A7FC
Any _GET_REAL_ESTATE_ACTIVATION_HASHES(Hash estateHash);
```

## Parameters
* **estateHash**:

## Return value

## Research
```json
{
 "rva": "0x0445EAE0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(hash)->2-cell array view {ptr +0x60, u16 count +0x68, stride 4} of the estate definition (1414d9d20); gamemodes loops over the elements after _GET_PROPERTY_INFO; noun guessed | blind second reading: _GET_REAL_ESTATE_AREA_HASHES"
}
```
