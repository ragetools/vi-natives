---
ns: AUDIO
aliases: ["_TUNE_OVERRIDE_RADIO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TURN_OVERRIDE_RADIO_OFF

```c
// 0x40AAB1CCD2216464
void _TURN_OVERRIDE_RADIO_OFF(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04BFA630",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool): looks up a station in the radio manager DAT_14ab5cdf8 (+4000/+0xfa8 map, keyed from the listener) and sends it the category-8 SharedBy10 message CCF4 sends; one call with 0; which radio it targets is guessed | third blind reading agrees: _TURN_PLAYER_RADIO_OFF"
}
```
