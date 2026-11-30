---
ns: DEBUG
confidence: verified-medium
---
## PRINTFLOAT

```c
// 0x9610EA9C780FFA36
void PRINTFLOAT(float value);
```

## Parameters
* **value**:

## Research
```json
{
 "rva": "0x03CCFCD0",
 "calls": 0,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Writes the float with \"%f;\" into the debug print stream; sits just before PRINTINT"
}
```
