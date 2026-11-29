---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_GLOBAL_TERRITORY_PROPERTY_FLAGS

```c
// 0xC907A21587638C98
void _CLEAR_GLOBAL_TERRITORY_PROPERTY_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06520",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_GLOBAL_TERRITORY_PROPERTY_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mask) -> 141ca33a0: ANDN of the global DAT_147bd1c98 (the word _GET_PROPERTY_DATA_OF_TERRITORY ORs into each record's +0x30), posts event 145cc9da0; scripts pass 1/2/4/8 in pairs with 0x052867662CC3A791 (currently SET_GLOBAL_BLOCK_CAN_BE_ACCESSED, which this pairing contradicts); per-record variant is ED8D"
}
```
