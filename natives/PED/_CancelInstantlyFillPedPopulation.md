---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CANCEL_INSTANTLY_FILL_PED_POPULATION

```c
// 0x6ABA2E98BEFAF6EC
void _CANCEL_INSTANTLY_FILL_PED_POPULATION();
```

## Research
```json
{
 "rva": "0x04BC74F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> 143b6c830: when the byte DAT_14a9ec598 is set calls 140cdc1b0(0), which clears it; IS_INSTANTLY_FILL_PED_POPULATION_FINISHED returns !DAT_14a9ec598 (144be8110); shared calls it next to IS_INSTANTLY_FILL_PED_POPULATION_FINISHED; CANCEL sorts after _CAN_PERSCHAR_OWNERSHIP_BE_CLAIMED and before CHANGE_PED_STAMINA"
}
```
