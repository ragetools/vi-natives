---
ns: ITEMDATABASE
aliases: ["GET_PART_CONDITION"]
confidence: rage.tools estimate low
---
## _GET_MODEL_PART_SCALE

```c
// 0x464CBA94B8F82BF2
float _GET_MODEL_PART_SCALE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84730",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_MODEL_PART_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the 64-bit key up in the same 0x70-stride table (1424e8790, 14763b978) as 0xC2CD1FDE and returns the float at entry +0x68; only a native.cs wrapper calls it. Noun guessed."
}
```
