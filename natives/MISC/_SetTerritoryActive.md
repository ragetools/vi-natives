---
ns: MISC
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_TERRITORY_ACTIVE

```c
// 0x8B744E64C8395EDC
void _SET_TERRITORY_ACTIVE(Hash compound, BOOL toggle);
```

## Parameters
* **compound**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C16490",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143c23700: when compound record byte +0x90 (same getter as _SET_TOTAL_OF_TERRITORY_STAT) differs, stores BOOL and posts a compound event; scripts pass compound hashes (compoundkingfishersbreedingcamp) with 1 beside _SET_STATE_FLAG_OF_COMPOUND; noun ACTIVE is a guess | third blind reading agrees: _SET_TERRITORY_ACTIVE_OF_COMPOUND"
}
```
