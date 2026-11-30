---
ns: MISC
aliases: ["_RESTORE_TERRITORY_STATE_FROM_PRESET"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESTORE_COMPOUND_STATE_FROM_PRESET

```c
// 0x45A95ACAA3489E76
BOOL _RESTORE_COMPOUND_STATE_FROM_PRESET(Hash compound, Hash preset);
```

## Parameters
* **compound**:
* **preset**:

## Return value

## Research
```json
{
 "rva": "0x03C12090",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, hash)->BOOL: finds (compound, preset) in the 0x50-byte table DAT_147bd1c70 and copies its fields into the compound record (142afa5f0); true if found. Scripts then pass 0x77E1632D to _SET_STATE_FLAG_OF_COMPOUND(compound,10,0,..). | blind second reading: _RESTORE_COMPOUND_SAVED_STATE"
}
```
