---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_PED_DOING_FORCED_ENTRY

```c
// 0x2C947385734B6018
BOOL _IS_PED_DOING_FORCED_ENTRY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5980",
 "calls": 38,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "145e8fd80: enter-vehicle task 0x9d active and the ped's vehicle-entry component (144dd7540) state +0x4e4 == joaat(\"forcedentry\") 0x6ABF7836, arg 0/1 selects flag +0x56c bit 5 clear/set; or a value 0xDD068F98 nonzero; sibling IS_PED_TRYING_TO_ENTER_A_LOCKED_VEHICLE tests joaat(\"trylockeddoor\") 0x305E0BF1 on the same field; used with IS_PED_JACKING"
}
```
