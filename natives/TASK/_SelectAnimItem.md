---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _SELECT_ANIM_ITEM

```c
// 0x3CF3A8C6822394F8
int _SELECT_ANIM_ITEM(int p0, Vector3 p1, int p2, int p3, int p4, int p5, float p6, Any p7, int p8, int p9, int p10, int p11, int p12, int p13, int p14, int p15, Any* p16, int p17, Any p18, BOOL p19);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:
* **p15**:
* **p16**:
* **p17**:
* **p18**:
* **p19**:

## Return value

## Research
```json
{
 "rva": "0x04952B90",
 "calls": 3,
 "arg_cells": 21,
 "return_cells": 1,
 "evidence": "FUN_145b55270 packs the arguments (set hash, owner Guid of 2 cells, ints, material id from 0xCF03D2E7BBA90DD6, a list) into a query, FUN_141d6ee30 on the item store FUN_141a93990 runs a weighted random pick (weights start at 1.0) and returns the chosen item hash or 0; script takes the set hash from tuning.GetHash and feeds the result to 0xA811ABDA63DACBFC, 0x80376182069907CD, 0xF4D1B81FBD5CBDE4 and 0x2EBDAACF261592AA"
}
```
