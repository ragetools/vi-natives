---
ns: MISC
confidence: rage.tools estimate low
---
## _DISABLE_SCRIPT_AREA

```c
// 0xED7D18ACFB48139F
void _DISABLE_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18D60",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_DISABLE_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1406d6d60: inserts the area id into hash set DAT_14751aa70 (14537e550 tests it, global override byte DAT_14751aa90 set by 0x0888FECCDB7E6084); 143cb75d0 skips an area's extension-0x8c processing when 14537e550(id,1) holds; 0x6C8431D01F4F5EDA (1406d6d00) removes it and scripts call one or the other on a bool; the earlier low name _ENABLE_ELEVATOR_SCRIPT_CONTROL on 0xBB64 (between) w"
}
```
