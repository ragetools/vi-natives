---
ns: MISC
aliases: ["_SHOULD_USE_METRIC_MEASUREMENTS_2"]
confidence: rage.tools exe-ghidra-official
---
## SHOULD_USE_METRIC_MEASUREMENTS

```c
// 0x45ADEEF5A743238A
BOOL SHOULD_USE_METRIC_MEASUREMENTS();
```

## Return value

## Research
```json
{
 "rva": "0x03E923D0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns setting 0x148fdc7f4 == 1; script multiplies a distance by 1.09361 (metres to yards) when false and picks the metric/imperial text label when true; official GTA V name, 0/1 cells, sorts between _SHOULD_USE_24_HOUR_CLOCK and _SHOULD_USE_METRIC_TEMPERATURE"
}
```
